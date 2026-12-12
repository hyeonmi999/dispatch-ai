# ==================================================
# 배차 상담 챗봇 (F-25)
# ==================================================
# 질문 한 건을 받아 알맞은 기능을 골라 부르고 그 결과로 답합니다.
#
# 처리 흐름
#   질문
#     ↓ 의도 분류 (키워드 규칙. 작은 모델에 기능 선택을 맡기지 않음)
#   predict / advise / ask / simulate / optimize / 범위 밖
#     ↓ 값 뽑기 (노선 · 날짜 · 시간 · 배차간격). 이전 대화의 값을 이어 씀
#   빠진 값이 있으면 되묻기 (clarify)
#     ↓ 기능 호출 (어댑터의 기존 기능을 그대로 부름. 로직을 다시 만들지 않음)
#   답변에 쓸 값(facts)만 추림
#     ↓ 문장 틀에 값 채우기
#   숫자 검증: 답변 속 숫자가 모두 facts·질문 값에 있는지 확인
#
# 원칙
# - 숫자는 기능이 돌려준 값만 씁니다. 문장 틀에 고정 숫자를 적지 않습니다.
# - 모든 답변은 needs_review=True (담당자 검토 필요)

import datetime as dt
import json
import logging
import math
import re
import time

from fastapi import HTTPException
from pydantic import ValidationError

from app.config import CHAT_DRIFT_WEEKS, CHAT_NOTE_ENABLED, CHAT_NOTE_MARK, CHAT_ROUTER_MAX_TOKENS, CHAT_NOTE_MAX, GUIDE_START_HOUR_NOTE, GUIDE_WALK_M_PER_MIN, NOT_FOUND_ANSWER, RAG_TOP_K
from app.core import llm as llm_module
from app.core.domain import DomainAdapter, InvalidRequest
from app.core.llm import LLMConfigError
from app.core.prompts import CHAT_NOTE_SYSTEM_MESSAGE, CHAT_ROUTER_SYSTEM_MESSAGE, CHAT_ROUTER_TOOLS

logger = logging.getLogger(__name__)

# ==================================================
# 1. 의도 분류 (키워드 규칙)
# ==================================================
# 위에서부터 차례로 확인합니다. 놓친 표현은 여기에 키워드를 추가합니다.

# 규정 질문이 분명한 단어: 노선이 함께 나와도 규정 질의응답으로 보냄
ASK_STRONG = ("규정", "조례", "규칙", "절차", "신고", "허가", "과징금", "과태료",
              "사업계획", "준공영", "려면", "시행령")
# 한 글자·두 글자 키워드는 다른 말에 섞여 들어가므로 앞뒤를 보고 판단
#   법: "법령·법에·운수사업법은"은 규정, "법원·방법"은 아님
#   인가: "인가를 받아야·인가 대상"은 규정, "몇 시인가요·인가대수"는 아님
_LAW_RE = re.compile(r"(?<!방)법(?:령|률|규|적|상|에|은|이|을|의|으로|\s|[?.!,]|$)")
_PERMIT_RE = re.compile(r"인가(?!요|대수|[?.!]|\s*$)")


def _is_regulation(text: str) -> bool:
    return _has(text, ASK_STRONG) or bool(_LAW_RE.search(text)) or bool(_PERMIT_RE.search(text))
# 노선이 없을 때만 규정 질문으로 보는 단어
# ("해야"는 넣지 않음: "증차해야 해?"는 규정이 아니라 배차 권고 질문)
ASK_WEAK = ("기준", "가능한가", "의무", "역할", "어떻게 구분")
OPTIMIZE_WORDS = ("최적화", "최적 배차", "전체 노선", "전 노선", "모든 노선")
SIMULATE_WORDS = ("시뮬", "바꾸면", "바꿨을 때", "바꾼다면", "으로 하면", "로 하면", "줄이면", "늘리면", "좁히면", "넓히면", "운행하면", "운행한다면",
                  # 2026-12-01 E-3: 바꿔 쓴 문항(문항마다 첫 번째 것)에서 놓친 가정 표현 — "간격을 조정하면", "단축하면"
                  # (같이 넣은 "할 경우·했을 때·했을 경우·한다면"은 새 문항 점수를 올리지 못하고 "15분 늦게 출발한다면 혼잡해?"·
                  #  "회의를 10분 연장할 경우"를 시뮬레이션으로 끌어와서 뺌. PR #53 리뷰, 2026-12-03)
                  "조정하면", "단축하면", "변경하면")
ADVISE_WORDS = ("권고", "증차", "감차", "늘려야", "줄여야", "늘릴까", "줄일까", "조정", "적당", "적정",
                # 2026-12-01 E-3: "운행 대수를 감축", "줄여도 무리가 없을지", "수요에 맞는 수준인지"
                "감축", "줄여도", "늘려도", "수요에 맞")
# 2026-12-01 E-3에서 넓힌 흔한 낱말은 조건을 붙여 받음 (PR #53 리뷰, 2026-12-03)
# '투입'·'운행 대수': 몇 대인지만 묻는 문장이면 노선 정보(인가대수) 질문 — "160번 운행 대수가 몇 대야?"
# 늘리고 줄이는 말이 함께 있으면 그대로 권고 — "몇 대 더 투입해야 해?"
ADVISE_FLEET_WORDS = ("투입", "운행 대수", "운행대수")
FLEET_COUNT_WORDS = ("몇 대", "몇대", "인가대수")
FLEET_CHANGE_WORDS = ("늘", "줄", "빼", "넣", "더", "추가")
# '알맞': 배차·간격을 말할 때만 — "배차 간격이 알맞아?"는 권고, "기사님 교대 인원 알맞아?"는 아님
ADVISE_FIT_WORDS = ("알맞",)
ADVISE_FIT_CONTEXT = ("간격", "배차", "텀", "운행", "횟수", "대수", "차량")
# "차를 더 넣어야 할까"도 배차 권고. '넣'만 찾으면 다른 주제에 걸리므로 차량 표현과 묶음.
# '차' 한 글자는 앞이 한글이면 다른 낱말(첫차·막차·주차·기차)이라 제외, '빼곡'도 제외 (PR #31 리뷰)
# 단 '배차'는 차량 표현이라 따로 넣음: "배차 더 넣어"가 위 제외에 함께 막혔었음 (PR #32 리뷰)
_ADVISE_VEHICLE_RE = re.compile(r"(?:버스|차량|배차|(?<![가-힣])차)(?:를|을)?\s*(?:(?:좀|더|조금|몇\s*대)\s*)*(?:넣|빼)(?!곡)")
# '추천' 자체는 업무 의도가 아님. 노선번호가 있는 도시락·숙소 추천을 배차 권고로 보내지 않음.
ADVISE_RECOMMEND_CONTEXT = ("배차", "증차", "감차", "간격", "운행횟수", "운행 횟수")
# 노선과 시간을 대고 "추천해줘"라고만 해도 배차 권고로 봄 ("150번 내일 8시 추천해줘"). 시간이 없으면 위 낱말이 있어야 함
ADVISE_RECOMMEND_TIME = ("출근", "퇴근", "오늘", "내일", "모레", "새벽", "아침", "저녁", "오전", "오후")
# 길안내: "A에서 B 어떻게 가?" (요금·규정을 묻는 말이 섞이면 규정 질문으로 봄)
GUIDE_WORDS = ("어떻게 가", "어떻게가", "가는 법", "가는법", "가는 방법", "가는 길", "가려면", "가고 싶", "갈 수 있",
               "갈래", "길안내", "길 안내", "길 알려", "환승", "몇 번 타", "뭐 타", "무슨 버스")
# 2026-12-01 E-3에서 더한 "이동하는 방법·이동 방법·이동할 수 있는·경로로 가·가면 될·버스 편"은 새 문항 점수를 올리지 못하고
# "160번 버스 편의시설"·"놀러 가면 될 곳"·"파일을 이동하는 방법"을 길안내로 끌어와서 뺌 (PR #53 리뷰, 2026-12-03)
# 노선번호를 말하지 않았을 때만 길안내로 보는 표현: "강남역 가는 버스 알려줘"
# ("160번은 종로 가는 버스야?"는 그 노선에 대한 질문이라 길안내가 아님)
GUIDE_NO_ROUTE_WORDS = ("가는 버스", "가는버스", "가는 노선")
GUIDE_BLOCK = ("규정", "조례", "요금", "할인", "절차")
# 노선 기본 정보: "160번 노선 알려줘", "143번 첫차 몇 시야?" (노선을 말했을 때만)
ROUTE_INFO_WORDS = ("노선 알려", "노선알려", "노선 정보", "노선정보", "노선도", "노선 좀", "어디서 어디", "어디 가", "어디가",
                    "어디로 가", "어디까지", "어디를", "경유", "지나", "정류장", "첫차", "막차", "기점", "종점",
                    "몇 분마다", "몇분마다", "배차간격이", "배차 간격이", "배차간격은", "배차 간격은", "운행시간", "운행 시간",
                    "인가대수", "몇 대", "어떤 버스", "무슨 노선", "소개",
                    "어떤 노선", "노선 안내", "노선안내")      # 2026-12-01 E-3
PREDICT_WORDS = ("몇 명", "몇명", "승객", "승차", "붐", "혼잡", "예측", "수요", "사람 많", "사람이 많", "여유", "한가", "탈까", "타나",
                 "이용객", "몰릴", "몰리")      # 2026-12-01 E-3: "이용객이 몰릴지"
# (같이 넣은 "탑승·인원·전망"은 새 문항 점수를 올리지 못하고 "휠체어 탑승 가능해?"·"회식 인원은?"을 예측으로 끌어와서 뺌.
#  PR #53 리뷰, 2026-12-03. 이어 묻기 판정(_is_followup)도 이 목록을 씀)
# 버스 업무와 관련된 질문인지 가리는 단어 (하나도 없고 노선도 없으면 범위 밖)
# 예측 오차 점검·재학습 권고 (요청 R-3): "재학습해야 해?", "이번 주 예측이 얼마나 빗나갔어?"
# 노선·날짜가 필요 없는 질문이라 다른 의도보다 먼저 봄 ("예측 오차"의 '예측'이 승객 예측으로 가지 않게)
DRIFT_WORDS = ("재학습", "모델 점검", "모델점검", "예측 오차", "예측오차", "오차 점검", "빗나", "모델 성능")
# "예측이 맞아?"는 노선이 없을 때만 오차 점검. "143번 내일 예측이 맞을까?"는 그 노선의 승객 예측을 묻는 말로 봄 (이슈 #75-5)
DRIFT_NO_ROUTE_WORDS = ("모델이 잘 맞", "예측이 잘 맞", "예측이 맞")
DRIFT_VERDICT = {"ok": "정상", "retrain": "재학습 권고", "insufficient": "판정 보류"}
DRIFT_MARK = {"ok": "✅", "retrain": "⚠️", "insufficient": "⏸️"}
DRIFT_REVIEW = {"approved": "승인", "held": "보류", "rejected": "반려"}    # 재학습 권고에 대한 담당자 결정 (retrain_review.status)
DOMAIN_WORDS = ("버스", "노선", "배차", "운행", "정류", "운수", "요금", "기사", "차량", "증차", "감차", "승객", "혼잡")

# 기능마다 꼭 있어야 하는 값
REQUIRED = {
    "predict": ("route", "date"),
    "advise": ("route", "date", "hour"),
    "simulate": ("route", "date", "hour", "interval"),
    "optimize": ("date", "hours"),
    "route_info": ("route",),
}
OUT_OF_SCOPE_ANSWER = "🙏 버스 승객 예측, 배차 권고, 노선 정보, 길안내, 운수 규정에 대한 질문에만 답할 수 있어요."

# 답변을 읽기 쉽게 하는 표시 (숫자가 아니므로 숫자 검증과 무관)
LEVEL_MARK = {"여유": "🟢", "보통": "🟡", "혼잡": "🟠", "매우혼잡": "🔴"}
ACTION_MARK = {"increase": "⬆️", "increase_limited": "⚠️", "decrease": "⬇️", "keep": "✅"}
OPTIMIZE_TOP_CHANGES = 6      # 최적화 답변에 보여 줄 변경 건수 (변경 폭이 큰 순)


def _has(text: str, words: tuple) -> bool:
    return any(w in text for w in words)


def classify(message: str, has_route: bool) -> str | None:
    """질문 한 건의 의도. 키워드가 하나도 안 맞으면 None"""
    guide_words = GUIDE_WORDS if has_route else GUIDE_WORDS + GUIDE_NO_ROUTE_WORDS
    if _has(message, guide_words):
        rest = message
        for word in guide_words:          # "가는 법"의 '법'을 규정 단어로 보지 않게 길안내 표현을 먼저 지움
            rest = rest.replace(word, " ")
        if not _has(rest, GUIDE_BLOCK) and not _LAW_RE.search(rest) and not _PERMIT_RE.search(rest):
            return "guide"
    drift_words = DRIFT_WORDS if has_route else DRIFT_WORDS + DRIFT_NO_ROUTE_WORDS
    if _has(message, drift_words) and not _has(message, GUIDE_BLOCK):
        return "drift"
    if _is_regulation(message):
        return "ask"
    if _has(message, OPTIMIZE_WORDS):
        return "optimize"
    if _has(message, SIMULATE_WORDS) and ("분" in message or "간격" in message):
        return "simulate"
    if not has_route and _has(message, ASK_WEAK):
        return "ask"                                   # "혼잡도는 어떻게 구분하나요?"
    if (_has(message, ADVISE_WORDS) or _ADVISE_VEHICLE_RE.search(message)
            or (_has(message, ADVISE_FLEET_WORDS) and (not _has(message, FLEET_COUNT_WORDS) or _has(message, FLEET_CHANGE_WORDS)))
            or (_has(message, ADVISE_FIT_WORDS) and _has(message, ADVISE_FIT_CONTEXT))
            or ("추천" in message and (_has(message, ADVISE_RECOMMEND_CONTEXT) or (
                has_route and (_has(message, ADVISE_RECOMMEND_TIME) or _HOUR_RE.search(message)))))):
        return "advise"
    if _has(message, PREDICT_WORDS):
        return "predict"
    if _has(message, ROUTE_INFO_WORDS):
        return "route_info"
    return None


# ==================================================
# 2. 값 뽑기 (노선 · 날짜 · 시간 · 배차간격)
# ==================================================

# 위에서부터 확인: "내일모레"를 "내일"보다 먼저 봐야 모레로 읽음
RELATIVE_DAYS = {"그저께": -2, "어제": -1, "내일모레": 2, "낼모레": 2, "모레": 2, "오늘": 0, "내일": 1}
# 요일: "다음주 월요일" · "이번 주 금요일" · "지난주 토요일" · "수요일" (주는 월요일부터, 주를 말하지 않으면 오늘 또는 다가오는 그 요일)
WEEKDAYS = "월화수목금토일"
WEEK_OFFSETS = {"지난": -1, "저번": -1, "이번": 0, "다음": 1, "담": 1}
_WEEKDAY_RE = re.compile(rf"(?:(지난|저번|이번|다음|담)\s*주\s*)?([{WEEKDAYS}])요일")
PM_WORDS = ("오후", "저녁", "밤", "낮")
NIGHT_PM_FROM = 6          # "밤 10시"는 22시, "밤 1시"는 1시 (밤은 6시부터만 오후로 봄)
BARE_PM_HOURS = range(1, 6)   # 오전·오후 없이 1~5시라고 하면 오후로 봄. 새벽·오전을 말했거나 심야버스(N…)면 그대로 (이슈 #63)
COMMUTE_HOURS = {"출근": 8, "퇴근": 18}     # "출근 시간"처럼 시각 없이 물을 때의 대표 시간대
COMMUTE_RANGES = {"출근": [7, 8, 9], "퇴근": [17, 18, 19]}   # 여러 시간대를 받는 기능(전 노선 최적화)에 쓰는 범위
_HOUR_RANGE_RE = re.compile(r"(오전|오후|아침|낮|저녁|밤|새벽)?\s*(\d{1,2})\s*시?\s*(?:~|-|부터|에서)\s*(오전|오후|아침|낮|저녁|밤|새벽)?\s*(\d{1,2})\s*시")

_ROUTE_RE = re.compile(r"(\d{1,4}(?:-\d)?)\s*번")
_ISO_DATE_RE = re.compile(r"(\d{4})-(\d{1,2})-(\d{1,2})")
_KOR_DATE_RE = re.compile(r"(\d{1,2})\s*월\s*(\d{1,2})\s*일")
_SLASH_DATE_RE = re.compile(r"(?<![\d/])(\d{1,2})/(\d{1,2})(?![\d/])")
_HOUR_RE = re.compile(r"(오전|오후|아침|낮|저녁|밤|새벽)?\s*(\d{1,2})\s*시(?!간)")
_CLOCK_RE = re.compile(r"(?<!\d)(\d{1,2}):\d{2}(?!\d)")
# "3시 30분"의 분은 시각. 단 "8시 10분 간격으로"처럼 뒤에 간격을 뜻하는 말이 오면 배차간격
_MINUTE_AFTER_HOUR_RE = re.compile(r"(\d{1,2}\s*시)\s*\d{1,2}\s*분(?!\s*(?:간격|마다|으로))")
_INTERVAL_RE = re.compile(r"(\d+(?:\.\d+)?)\s*분")
_WORD_RE = re.compile(r"[0-9A-Za-z가-힣\-]+")
ROUTE_PARTICLES = ("번은", "번이", "번의", "번도", "번을", "번", "은", "는", "이", "가", "을", "를", "의", "도")


def _is_pm(word: str | None, hour: int) -> bool:
    if word == "밤":
        return NIGHT_PM_FROM <= hour < 12
    return word in PM_WORDS and hour < 12


def _named_route(message: str, names: list[str]) -> str | None:
    """숫자만으로 되지 않은 노선 이름 찾기: "N13번", "새벽A160번은", "01A" (160번으로 잘못 읽지 않게 먼저 확인)"""
    special = {n for n in names if not n.isdigit()}
    if not special:
        return None
    for token in _WORD_RE.findall(message):
        candidates = [token] + [token[: -len(p)] for p in ROUTE_PARTICLES if token.endswith(p) and len(token) > len(p)]
        hit = next((c for c in candidates if c in special), None)
        if hit:
            return hit
    return None


def _safe_date(year: int, month: int, day: int) -> dt.date | None:
    try:
        return dt.date(year, month, day)
    except ValueError:
        return None


def extract(message: str, routes: list[str], today: dt.date, all_routes: list[str] | None = None) -> dict:
    """질문에서 찾은 값만 담아 돌려줍니다 (없는 값은 키 자체가 없음)

    routes: 예측하는 노선. all_routes: 길안내가 아는 전체 노선 이름 (N13·01A처럼 숫자가 아닌 이름을 찾는 데 씀)
    """
    slots: dict = {}

    # 노선: 숫자가 아닌 이름(N13) → "160번" → 아는 노선번호가 단독으로 나온 경우
    named = _named_route(message, all_routes or [])
    m = _ROUTE_RE.search(message)
    if named:
        slots["route"] = named
    elif m:
        slots["route"] = m.group(1)
    else:
        for route in sorted(routes, key=len, reverse=True):
            if re.search(rf"(?<![\d.\-/:]){re.escape(route)}(?![\d.\-/:]|\s*[월일시분명회대년%])", message):
                slots["route"] = route
                break

    # 날짜
    found = None
    if m := _ISO_DATE_RE.search(message):
        found = _safe_date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    elif m := _KOR_DATE_RE.search(message):
        found = _safe_date(today.year, int(m.group(1)), int(m.group(2)))
    elif m := _SLASH_DATE_RE.search(message):
        found = _safe_date(today.year, int(m.group(1)), int(m.group(2)))
    elif m := _WEEKDAY_RE.search(message):
        weekday = WEEKDAYS.index(m.group(2))
        if m.group(1):
            monday = today - dt.timedelta(days=today.weekday())
            found = monday + dt.timedelta(weeks=WEEK_OFFSETS[m.group(1)], days=weekday)
        else:
            found = today + dt.timedelta(days=(weekday - today.weekday()) % 7)
    else:
        for word, offset in RELATIVE_DAYS.items():
            if word in message:
                found = today + dt.timedelta(days=offset)
                break
    if found:
        slots["date"] = found.isoformat()

    # 시간: "오후 3시" · "15시" · "15:00" · "출근 시간"
    hour = None
    night_route = str(slots.get("route", "")).upper().startswith("N")
    if m := _HOUR_RE.search(message):
        hour = int(m.group(2))
        if _is_pm(m.group(1), hour):
            hour += 12
        elif m.group(1) is None and hour in BARE_PM_HOURS and not night_route:
            hour += 12          # 오전·오후 없는 "3시"는 오후 3시 (그 시간엔 대부분 노선이 운행하지 않음, 이슈 #63)
        elif m.group(1) in ("오전", "밤", "새벽") and hour == 12:
            hour = 0
            if m.group(1) == "밤" and found:     # "밤 12시"는 다음 날 0시 (이슈 #63)
                slots["date"] = (found + dt.timedelta(days=1)).isoformat()
    elif m := _CLOCK_RE.search(message):
        hour = int(m.group(1))
    else:
        for word, value in COMMUTE_HOURS.items():
            if word in message:
                hour = value
                break
    if hour is not None and 0 <= hour <= 23:
        slots["hour"] = hour

    # 시간 범위: "6시부터 9시", "7~9시", "출근 시간" → 여러 시간대 (전 노선 최적화용)
    # 오전·오후 없는 1~5시는 하나짜리 시각과 같은 규칙으로 오후 ("3시부터 5시까지" → 15~17시, PR #68 리뷰)
    def clock(word, value):
        value = int(value)
        bare_pm = word is None and value in BARE_PM_HOURS and not night_route
        return value + 12 if _is_pm(word, value) or bare_pm else value
    if m := _HOUR_RANGE_RE.search(message):
        start, end = clock(m.group(1), m.group(2)), clock(m.group(3) or m.group(1), m.group(4))
        if m.group(3) is None and start > end and start <= end + 12 <= 23:
            end += 12           # 끝에 오전·오후를 말하지 않았으면 오후: "3시부터 9시" → 15~21시, "오전 9시부터 3시" → 9~15시 (이슈 #75-1)
        if 0 <= start <= end <= 23:
            slots["hours"] = list(range(start, end + 1))
        else:
            slots.pop("hour", None)     # 순서를 정할 수 없는 범위("5시부터 12시", "밤 10시부터 1시")는 한 시간으로 줄이지 않고 되물음
    elif "hour" in slots and not _HOUR_RE.search(message) and not _CLOCK_RE.search(message):
        word = next((w for w in COMMUTE_RANGES if w in message), None)
        if word:
            slots["hours"] = COMMUTE_RANGES[word]

    # 배차간격(분): "3시 30분"의 분은 간격이 아니므로 먼저 지움
    m = _INTERVAL_RE.search(_MINUTE_AFTER_HOUR_RE.sub(r"\1", message))
    if m:
        slots["interval"] = float(m.group(1))

    return slots


# 길안내의 출발·도착: "정릉우체국앞에서 종로3가역 어떻게 가?" / "여기서 신동중학교 가는 법"
FROM_SUFFIXES = ("에서", "부터")
HERE_WORDS = ("여기", "위치", "이곳", "지금", "내가 있는", "근처")
HERE_FROM = ("여기서", "거기서", "이곳서")      # '서'만 붙는 출발 표현 ("강남경찰서"의 '서'는 출발 조사가 아님)
# 장소가 아닌 말: 시간·날짜(조사가 붙은 것 포함)와 기능어
_NOT_A_PLACE_RE = re.compile(
    r"^(?:\d{4}-\d{1,2}-\d{1,2}|\d{1,2}/\d{1,2}|[0-9]+(?:시|월|일|분|번)?|오전|오후|아침|낮|저녁|밤|새벽|그저께|어제|오늘|내일|내일모레|낼모레|모레|지금"
    r"|(?:지난|저번|이번|다음|담)\s*주|(?:지난|저번|이번|다음|담)?주?[월화수목금토일]요일)"
    r"(?:에|엔|에는|은|는|쯤|쯤에|까지|부터)?$")
NOT_PLACE_WORDS = {"가는", "가려는", "가는데", "가려고", "갈", "가", "타고", "타는", "버스", "버스로", "버스는", "노선", "어떤", "무슨",
                   "몇", "번", "좀", "빨리", "제일", "가장", "그럼", "그러면", "아니", "혹시",
                   "어느", "제가", "내가", "있는", "이", "출발해", "출발해서", "현재",
                   "다음", "이번", "지난", "저번", "주"}      # "다음 주 월요일"처럼 띄어 쓴 주      # 2026-12-01 E-3: "제가 있는 이 위치에서 … 어떤"
_PLACE_NUMBER_RE = re.compile(r"^\d+번$")     # "1번 출구"의 1번: 장소 이름 가운데에서만 이어 붙임
TO_SUFFIXES = ("까지", "으로", "에")            # 도착 이름 끝의 조사 ('로'는 "을지로"처럼 이름 끝과 같아서 넣지 않음)
# 문장에서 길안내 표현이 시작되는 곳을 찾을 때는 '환승'을 빼고 봄 ("서울역버스환승센터"에서 자르지 않게)
GUIDE_CUT_WORDS = tuple(w for w in GUIDE_WORDS + GUIDE_NO_ROUTE_WORDS if w != "환승")


def extract_places(message: str) -> dict:
    """길안내 질문에서 출발·도착 이름을 뽑음. 조사는 떼지 않고 그대로 넘김 (정류장 이름 대조는 길안내 기능이 함)

    돌려주는 값: origin(출발 이름) · from_here(현재 위치에서 출발) · destination(도착 이름) 중 찾은 것만
    """
    positions = [message.find(w) for w in GUIDE_CUT_WORDS if w in message]
    head = message[:min(positions)] if positions else message
    tokens = head.split()
    is_place = lambda t: not _NOT_A_PLACE_RE.match(t) and t not in NOT_PLACE_WORDS and not _has(t, HERE_WORDS)  # noqa: E731
    ends_place = lambda t: t.endswith(TO_SUFFIXES)                                                              # noqa: E731
    out: dict = {}
    used: set[int] = set()
    for i, token in enumerate(tokens):
        suffix = next((s for s in FROM_SUFFIXES if token.endswith(s) and len(token) > len(s)), None)
        taken = "origin" in out or "from_here" in out
        if token in HERE_FROM and not taken:
            out["from_here"] = True
            used.add(i)
        elif suffix and not taken:
            name = token[: -len(suffix)]
            used.add(i)
            if _has(name, HERE_WORDS):
                out["from_here"] = True
                continue
            # 바로 앞에 붙은 장소 낱말도 이름의 일부: "강남역 1번 출구에서" → 강남역1번출구 (이슈 #63: 전에는 "출구"만 남음)
            # 도착 조사로 끝나는 낱말("종로3가까지")에서는 멈추고, 맨 앞의 "N번"(노선번호)은 붙이지 않음
            j = i - 1
            while j >= 0 and not ends_place(tokens[j]) and (is_place(tokens[j]) or _PLACE_NUMBER_RE.match(tokens[j])):
                j -= 1
            parts = tokens[j + 1:i] + [name]
            while len(parts) > 1 and _PLACE_NUMBER_RE.match(parts[0]):
                parts.pop(0)
            used.update(range(i - len(parts) + 1, i))
            out["origin"] = "".join(parts)
    # 도착: 출발에 쓰지 않은 낱말 중 마지막 장소 낱말 덩어리. "서울역 버스환승센터" → 서울역버스환승센터 (이슈 #63)
    # "까지·으로·에"로 끝나는 덩어리가 있으면 그것이 도착 ("서울역까지 급하게" → 서울역까지)
    run: list[str] = []
    last: list[str] = []
    marked: list[str] = []
    for i, token in enumerate(tokens):
        if i not in used and (is_place(token) or (run and _PLACE_NUMBER_RE.match(token))):
            run.append(token)
            if not ends_place(token):
                continue
            marked = run
        if run:
            last, run = run, []
    last = marked or run or last
    if last:
        out["destination"] = "".join(last)
    return out


# ==================================================
# 3. 숫자 검증
# ==================================================

_NUMBER_RE = re.compile(r"\d+(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?")


def _numbers_in(text: str) -> list[tuple[float, int]]:
    """문장 속 숫자와 소수 자릿수: "1,234.5" → (1234.5, 1)"""
    out = []
    for token in _NUMBER_RE.findall(text):
        token = token.replace(",", "")
        out.append((float(token), len(token.split(".")[1]) if "." in token else 0))
    return out


def _collect_numbers(value) -> set[float]:
    """dict·list·문자열 안의 숫자를 모두 모음 (bool 제외)"""
    if isinstance(value, bool) or value is None:
        return set()
    if isinstance(value, (int, float)):
        return set() if isinstance(value, float) and math.isnan(value) else {float(value)}
    if isinstance(value, str):
        return {n for n, _ in _numbers_in(value)}
    if isinstance(value, dict):
        value = list(value.values())
    out: set[float] = set()
    for item in value:
        out |= _collect_numbers(item)
    return out


def verify_numbers(answer: str, *evidence) -> bool:
    """답변 속 숫자가 모두 근거 값에 있으면 True.

    표시 자릿수가 달라도 같은 값이면 통과합니다 (0.618을 0.61이나 0.62로 쓴 경우).
    """
    allowed = _collect_numbers(list(evidence))
    for shown, digits in _numbers_in(answer):
        scale = 10 ** digits
        if not any(
            abs(round(a, digits) - shown) < 1e-9 or abs(math.floor(a * scale + 1e-9) / scale - shown) < 1e-9
            for a in allowed
        ):
            return False
    return True


# --- LLM이 다시 쓴 문장의 숫자 확인 (verify_numbers보다 엄격함) ---
# verify_numbers는 "근거에 있는 숫자인가"만 봐서, 날짜의 20을 "20명"으로 쓰거나 0.618을 "1"로 쓰거나
# 예측과 작년 값을 바꿔 써도 통과함. 다시 쓴 문장은 문장 틀 답변과 "값 + 단위"가 같아야 하고, 순서와 설명도 같아야 함.
_UNIT_NUMBER_RE = re.compile(r"(\d+(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)\s*(km|명|분|회|대|시(?!간)|번|개|곳|안|m|%|건|배)?")
_SENTENCE_END_RE = re.compile(r"[.!?\n]")
_CLAUSE_END_RE = re.compile(r"[.!?\n,]")
_SENTENCE_GAP_RE = re.compile(r"(?<=[.!?])\s+")       # 문장 사이. 소수점과 정류장 이름 속 마침표("가락시장.가락시장역")에서는 끊지 않음
_KOREAN_WORD_RE = re.compile(r"[가-힣]{2,}")
# 같은 뜻으로 바꿔 쓰는 설명은 한 가지 말로 봄 ("현재 6분"의 현재 = 문장 틀의 "지금")
LABEL_SYNONYMS = (("현재", "지금"), ("현행", "지금"), ("기존", "지금"), ("예측", "예상"), ("전망", "예상"),
                  ("지난해", "작년"), ("전년", "작년"), ("실측", "실제"), ("권장", "권고"))
# 어느 때의 값인지 알려 주는 말. 문장 틀에서 한 문장에만 나오면, 그 말이 붙은 숫자는 그 문장의 값이어야 함
FRAME_KEYS = ("지금", "예상", "작년", "실제", "그때")
# 숫자의 뜻을 바꾸는 말: 문장 틀에 없는데 다시 쓴 문장에 있으면 버림
_NUMBER_MODIFIER_RE = re.compile(r"[두세네몇]\s?배|절반|미만|이상|이하|초과")
_KOREAN_NUMBER_RE = re.compile(r"(?<![가-힣])(?:수|몇)?[일이삼사오육칠팔구십백천만]+\s?(?:명|회|퍼센트)(?![가-힣])")


def _unit_numbers(text: str) -> tuple[list[tuple[float, str, str, str]], set[str]]:
    """([(값, 단위, 앞 구절, 뒤 구절)], {날짜})

    앞 구절은 같은 문장에서 바로 앞 숫자 뒤부터 이 숫자 앞까지, 뒤 구절은 이 숫자 뒤부터 쉼표·문장 끝까지
    (다음 숫자가 먼저 나오면 그 말은 다음 숫자의 설명이므로 빈 문자열).
    날짜(2026-11-20, 11월 20일)는 숫자 목록에 넣지 않고 따로 모음 (날짜의 20이 "20명"의 근거가 되지 않게).
    연도를 적은 날짜는 연도까지("2026-11-20"), 월·일만 적은 날짜는 "11-20"으로 모음.
    """
    dates: set[str] = set()

    def take_date(match: re.Match) -> str:
        groups = match.groups()
        year = f"{int(groups[0]):04d}-" if len(groups) == 3 else ""
        dates.add(f"{year}{int(groups[-2]):02d}-{int(groups[-1]):02d}")
        return " " * len(match.group(0))       # 자리를 그대로 두어 앞 구절이 이어 붙지 않게
    text = _KOR_DATE_RE.sub(take_date, _ISO_DATE_RE.sub(take_date, text))
    matches = list(_UNIT_NUMBER_RE.finditer(text))
    out, last = [], 0
    for i, match in enumerate(matches):
        before = _SENTENCE_END_RE.split(text[last:match.start()])[-1]
        rest = text[match.end():matches[i + 1].start()] if i + 1 < len(matches) else text[match.end():]
        end = _CLAUSE_END_RE.search(rest)
        after = rest[:end.start()] if end else ("" if i + 1 < len(matches) else rest)
        out.append((float(match.group(1).replace(",", "")), match.group(2) or "", before, after))
        last = match.end()
    return out, dates


def _label_keys(phrase: str) -> list[str]:
    """구절에서 설명하는 말의 앞 두 글자: "작년 같은 요일은" → [작년, 같은, 요일] (조사가 달라도 같게 보려고 두 글자만)"""
    return [next((same for word_start, same in LABEL_SYNONYMS if word.startswith(word_start)), word[:2])
            for word in _KOREAN_WORD_RE.findall(phrase)]


def _frame_values(template: str) -> dict[str, set[tuple[float, str]]]:
    """문장 틀에서 한 문장에만 나오는 '때를 알리는 말' → 그 문장에 있는 (값, 단위)"""
    found: dict[str, list[set]] = {}
    for sentence in _SENTENCE_GAP_RE.split(template):
        numbers, _ = _unit_numbers(sentence)
        pairs = {(value, unit) for value, unit, _, _ in numbers}
        for key in set(_label_keys(sentence)) & set(FRAME_KEYS):
            found.setdefault(key, []).append(pairs)
    return {key: groups[0] for key, groups in found.items() if len(groups) == 1}


def same_numbers(answer: str, template: str) -> bool:
    """다시 쓴 답변의 숫자가 문장 틀 답변과 같은 뜻으로 쓰였으면 True.

    1) 값과 단위가 문장 틀에 있는 짝이어야 함 (3,133명 → "3,133명"만. "3,133회"나 "3,100명"은 안 됨)
    2) 같은 단위의 서로 다른 값은 문장 틀과 같은 순서 ("7.5분에서 7분으로"를 "7분에서 7.5분으로"로 바꾸면 안 됨)
    3) 숫자 앞의 설명이 다른 값의 설명이면 안 됨 ("작년 3,133명"인데 3,133은 예상 값인 경우)
    4) 때를 알리는 말(지금·예상·작년 등)이 붙은 숫자는 문장 틀에서 그 말이 있는 문장의 값이어야 함 ("현재 혼잡도는 0.73"의 0.73은 증차 뒤 예상)
    5) 문장 틀에 없는 오전·오후, "두 배·미만·이상", 한글로 쓴 숫자("삼천 명")가 있으면 안 됨
    뜻이 같아도 순서를 바꿔 쓴 답은 버려짐 → 문장 틀 답변을 그대로 씀 (틀린 답을 내보내는 것보다 안전).
    """
    wanted, wanted_dates = _unit_numbers(template)
    shown, shown_dates = _unit_numbers(answer)
    if not shown_dates <= wanted_dates | {date[-5:] for date in wanted_dates}:
        return False
    pairs = [(value, unit) for value, unit, _, _ in wanted]
    if any((value, unit) not in pairs for value, unit, _, _ in shown):
        return False
    # 5) 숫자의 뜻을 바꾸는 말
    squeeze = lambda found: {re.sub(r"\s", "", word) for word in found}
    half_days = {(m.group(1), int(m.group(2))) for m in _HOUR_RE.finditer(template) if m.group(1)}
    if any(m.group(1) and (m.group(1), int(m.group(2))) not in half_days for m in _HOUR_RE.finditer(answer)):
        return False
    for pattern in (_NUMBER_MODIFIER_RE, _KOREAN_NUMBER_RE):
        if not squeeze(pattern.findall(answer)) <= squeeze(pattern.findall(template)):
            return False
    # 4) 때를 알리는 말: 앞 구절에서는 숫자에 가장 가까운 말, 뒤 구절에서는 첫 말
    frames = _frame_values(template)
    for value, unit, before, after in shown:
        near = ([key for key in _label_keys(before) if key in frames][-1:]
                or [key for key in _label_keys(after) if key in frames][:1])
        if near and (value, unit) not in frames[near[0]]:
            return False

    # 단위별로: 문장 틀에서 값이 처음 나온 순서, 값마다 그 값에만 붙은 설명
    for unit in {unit for _, unit in pairs}:
        order: list[float] = []
        labels: dict[float, set[str]] = {}
        for value, u, before, _ in wanted:
            if u == unit:
                if value not in order:
                    order.append(value)
                labels.setdefault(value, set()).update(_label_keys(before))
        if len(order) < 2:
            continue
        own = {v: keys - set().union(*(labels[o] for o in order if o != v)) for v, keys in labels.items()}
        owner = {key: v for v, keys in own.items() for key in keys}
        seen: list[float] = []
        for value, u, before, _ in shown:
            if u != unit:
                continue
            if value not in seen:
                if any(order.index(value) < order.index(s) for s in seen):
                    return False                                   # 2) 순서가 바뀜
                seen.append(value)
            marks = [key for key in _label_keys(before) if key in owner]
            if marks and owner[marks[-1]] != value:
                return False                                       # 3) 가장 가까운 설명이 다른 값의 것
    return True


# --- LLM이 문장을 다듬다가 결론을 뒤집는 것을 막는 확인 (숫자는 같아도 "유지"를 "감차해도 됨"으로 바꾸는 경우) ---
# 권고마다 답변에 꼭 있어야 하는 말과, 있으면 안 되는 말 (다른 권고를 뜻하는 말)
ACTION_MUST = {
    "increase": ("단축", "증차", "늘리", "늘려"),
    "increase_limited": ("최소 배차간격", "별도 대책", "한계"),
    "decrease": ("감차", "줄이", "줄여"),
    "keep": ("유지",),
}
ACTION_FORBID = {
    "increase": ("유지", "감차", "줄이", "줄여"),
    "increase_limited": ("감차", "줄이", "줄여"),
    "decrease": ("증차", "늘리", "늘려", "단축", "유지"),
    "keep": ("증차", "감차", "단축", "늘리", "늘려", "줄이", "줄여"),
}
LEVELS = ("매우혼잡", "혼잡", "보통", "여유")
# 뒤에 오면 뜻이 뒤집히는 말: "감차하지 않아도", "유지보다는", "혼잡하지 않습니다", "여유가 없습니다", "증차는 보류"
# 같은 문장 끝까지 봄 (쉼표 뒤, 멀리 떨어진 부정도 잡음). "안"·"못"은 낱말일 때만 ("방안"·"잘못"은 아님)
_NEGATION_AFTER = (r"[^.!?\n]*?(?:않|없|말고|마세요|마십|보다|아니|아닙|아닌|어렵|불필요|보류|대신|반대"
                   r"|(?<![가-힣])안\s|(?<![가-힣])못|거리가\s?[멀멉]|풀렸|풀립|해소됐|해소되었)")
NOT_LEVEL_PHRASES = ("혼잡도", "혼잡 구간", "혼잡 단계")          # 단계를 말하는 것이 아닌 표현
_CROWDED_CLAIM_RE = re.compile(r"붐비(?!는 구간)|붐빕|붐벼|붐빌")   # "가장 붐비는 구간"은 문장 틀에도 있는 표현
CALM_CLAIMS = ("한산", "한가", "널널", "쾌적")
_OPTION_NO_RE = re.compile(r"(\d+)\s*안")


def _negated(text: str, words: tuple) -> bool:
    return any(re.search(re.escape(word) + _NEGATION_AFTER, text) for word in words)


def keeps_meaning(answer: str, facts: dict) -> bool:
    """다시 쓴 답변이 권고 방향·혼잡 단계·추천 경로를 그대로 전하면 True"""
    action = facts.get("action")
    if action:
        must = ACTION_MUST.get(action, ())
        if not _has(answer, must) or _negated(answer, must) or _has(answer, ACTION_FORBID.get(action, ())):
            return False
    level = facts.get("level")
    if level:
        rest = answer.replace("매우 혼잡", "매우혼잡")
        for phrase in NOT_LEVEL_PHRASES:
            rest = rest.replace(phrase, " ")
        if _negated(rest, (level,)):
            return False
        # 다른 단계는 적지 않아야 함 ("혼잡"은 "매우혼잡"에도 들어 있어 긴 말부터 지우며 확인)
        found = False
        for word in LEVELS:
            if word in rest:
                if word != level:
                    return False
                found = True
            rest = rest.replace(word, " ")
        # 단계를 적지 않았으면 붐빈다·한산하다는 말을 하지 않아야 하고, 적었으면 그 단계와 어긋나는 말을 하지 않아야 함
        crowded, calm = bool(_CROWDED_CLAIM_RE.search(rest)), _has(rest, CALM_CLAIMS)
        if not found and (crowded or calm):
            return False
        if (level == "여유" and crowded) or (level in ("혼잡", "매우혼잡") and calm):
            return False
    recommended = facts.get("recommended_no")
    if recommended:
        # 길안내: "추천"을 말한 문장의 "N안"은 추천 경로의 번호여야 함
        for sentence in _SENTENCE_END_RE.split(answer):
            if "추천" in sentence and any(int(n) != recommended for n in _OPTION_NO_RE.findall(sentence)):
                return False
    return True


# ==================================================
# 4. 기능 호출 → 답변에 쓸 값(facts) → 문장
# ==================================================

def _people(value) -> str:
    return f"{int(round(value)):,}명"


def _short(value) -> str:
    """7.0 → 7, 7.5 → 7.5"""
    return f"{value:g}"


def _floor2(value) -> str:
    """혼잡도는 화면(fmtCongestion)과 같게 소수 둘째 자리에서 버림 (0.798을 0.80으로 올리면 단계와 어긋남)"""
    return f"{math.floor(value * 100 + 1e-9) / 100:.2f}"


def _sources(items: list[dict] | None) -> list[dict]:
    keys = ("id", "document", "article", "page", "url", "score", "snippet")
    return [{k: s.get(k) for k in keys} for s in items or []]


def _predict(adapter: DomainAdapter, slots: dict, **_) -> tuple[dict, str, list[dict], dict]:
    args = {k: slots[k] for k in ("route", "date", "hour") if k in slots}
    result = adapter.predict(dict(args))
    route, date = result["route"], result["date"]

    if "hour" not in args:
        peak = max(result["hourly"], key=lambda h: h["pred"] or 0)
        s = result["summary"]
        facts = {"route": route, "date": date, "pred_total": s["pred_total"], "baseline_total": s["baseline_total"],
                 "actual_total": s["actual_total"], "peak_hour": peak["hour"], "peak_pred": peak["pred"]}
        answer = f"🚌 {route}번 {date} 하루 예상 승차는 {_people(s['pred_total'])}입니다."
        if s["baseline_total"] is not None:
            answer += f" 작년 같은 요일은 {_people(s['baseline_total'])}이었습니다."
        if s["actual_total"] is not None and not result["is_forecast"]:
            answer += f" 실제 승차는 {_people(s['actual_total'])}이었습니다."
        answer += f"\n⏰ 승차가 가장 많은 시간대는 {peak['hour']}시({_people(peak['pred'])})입니다."
        return args, answer, [], facts

    hour = args["hour"]
    row = next((h for h in result["hourly"] if h["hour"] == hour), None)
    if row is None or row["pred"] is None:
        raise HTTPException(422, f"{route}번 {hour}시는 운행 데이터가 없는 시간대입니다")
    congestion = result.get("congestion") or {}
    facts = {"route": route, "date": date, "hour": hour, "pred": row["pred"], "baseline": row["baseline"],
             "actual": row["actual"], "congestion": congestion.get("ratio"), "level": congestion.get("level")}
    answer = f"🚌 {route}번 {date} {hour}시 예상 승차는 {_people(row['pred'])}입니다."
    if row["baseline"] is not None:
        answer += f" 작년 같은 요일·시간대는 {_people(row['baseline'])}이었습니다."
    if row["actual"] is not None and not result["is_forecast"]:
        answer += f" 실제 승차는 {_people(row['actual'])}이었습니다."
    if congestion.get("ratio") is not None:
        answer += (f"\n{LEVEL_MARK.get(congestion['level'], '')} 가장 붐비는 구간의 혼잡도는"
                   f" {_floor2(congestion['ratio'])}({congestion['level']})입니다.")
    return args, answer, [], facts


def _advise(adapter: DomainAdapter, slots: dict, llm: str, embedding: str, **_) -> tuple[dict, str, list[dict], dict]:
    args = {k: slots[k] for k in ("route", "date", "hour")}
    # 규정 요약은 LLM 없이 근거 조항만 붙임 (빠름). 문장이 필요하면 규정을 따로 물으면 됨
    result = adapter.advise(dict(args), llm, embedding, False)
    rec, cur, con = result["recommendation"], result["current"], result["congestion"]
    peak = result["prediction"]["peak_segment"]
    facts = {
        "route": result["route"], "date": result["date"], "hour": result["hour"],
        "action": rec["action"], "label": rec["label"],
        "current_interval_min": cur["interval_min"], "current_trips_per_hour": cur["trips_per_hour"],
        "congestion": con["ratio"], "level": con["level"],
        "peak_from": peak["from_name"], "peak_to": peak["to_name"],
        "recommended_interval_min": rec["recommended_interval_min"],
        "expected_congestion": rec["expected_congestion"], "extra_buses": rec["extra_buses"],
    }
    answer = (
        f"{ACTION_MARK.get(rec['action'], '')} {facts['route']}번 {facts['date']} {facts['hour']}시 권고는 '{rec['label']}'입니다."
        f"\n🚌 지금은 약 {_short(cur['interval_min'])}분 간격(시간당 {_short(cur['trips_per_hour'])}회)이고,"
        f"\n{LEVEL_MARK.get(con['level'], '')} 가장 붐비는 구간({peak['from_name']} → {peak['to_name']})의"
        f" 혼잡도는 {_floor2(con['ratio'])}({con['level']})입니다."
    )
    if rec["action"] == "keep":
        answer += "\n지금 배차간격을 유지해도 됩니다."
    else:
        answer += (f"\n👉 권고 배차간격은 {_short(rec['recommended_interval_min'])}분이고,"
                   f" 그때 예상 혼잡도는 {_floor2(rec['expected_congestion'])}입니다.")
        if rec["extra_buses"] > 0:
            answer += f" 버스가 약 {rec['extra_buses']}대 더 필요합니다."
    answer += "\n📝 최종 결정은 담당자 검토가 필요합니다."
    return args, answer, _sources(result["evidence"].get("sources")), facts


def _ask(adapter: DomainAdapter, message: str, llm: str, embedding: str, use_llm: bool, role: str = "citizen", **_) -> tuple[dict, str, list[dict], dict]:
    # role(문서 열람 역할)에 따라 볼 수 없는 등급의 문서는 검색에서 빠짐 (F-37)
    result = adapter.knowledge_base.ask(message, llm, embedding, RAG_TOP_K, use_llm, role=role)
    sources = _sources(result.get("sources"))
    if not result["found"]:
        return {"question": message}, NOT_FOUND_ANSWER, [], {}
    if result.get("answer"):
        answer = result["answer"]
    else:   # use_llm=False 이거나, 외부 전송이 막혀 근거만 돌아온 경우 (이유는 note에)
        lines = "\n".join(f"[{s['id']}] {s['document']} · {s['article']}" for s in sources)
        answer = f"📚 관련 조항 {len(sources)}건을 찾았습니다. 아래 근거를 확인하세요.\n{lines}"
        if use_llm and result.get("note"):
            answer += f"\nℹ️ {result['note']}"
    return {"question": message}, answer, sources, {"sources": sources, "llm_answer": bool(result.get("answer"))}


def _walk_line(start: str, end: str, meters: int, minutes: int | None, direction: str | None) -> str:
    """걷는 구간 한 줄: '   🚶 현재 위치 → 숭덕초교: 북동쪽으로 약 212m, 걸어서 약 4분'"""
    toward = f"{direction}으로 " if direction else ""
    time = f", 걸어서 약 {minutes}분" if minutes else ""
    return f"   🚶 {start} → {end}: {toward}약 {meters}m{time}"


def _guide(adapter: DomainAdapter, slots: dict, **_) -> tuple[dict, str, list[dict], dict]:
    args = {k: slots[k] for k in ("origin", "destination", "lat", "lng", "date", "hour") if slots.get(k) is not None}
    result = adapter.guide(dict(args))
    origin, dest, options = result["origin"], result["destination"], result["options"]
    history_note = (f"↩️ 출발지는 앞에서 말씀하신 {origin['stop']}(으)로 했습니다. 다른 곳이면 '○○에서' 또는 '여기서'라고 알려 주세요."
                    if slots.get("origin_from_history") else None)

    here = origin.get("label") == "현재 위치"
    # 현재 위치에서 출발하면 제목도 '현재 위치'로: 가장 가까운 정류장 이름을 출발지처럼 적으면 거기서 타는 것으로 읽힘
    lines = [f"🧭 {'현재 위치' if here else origin['stop']} → {dest['stop']} ({result['date']} {result['hour']}시 기준)"]
    facts = {"date": result["date"], "hour": result["hour"], "origin": origin["stop"], "destination": dest["stop"],
             "numbers": list(range(1, len(options) + 1)), "options": [], "walk_m_per_min": GUIDE_WALK_M_PER_MIN}
    if history_note:
        lines.append(history_note)
    if result.get("requested_date"):
        facts["requested_date"] = result["requested_date"]
        lines.append(f"📅 {result['requested_date']}은 예측 범위 밖이라, 같은 요일인 {result['date']}의 혼잡도·배차간격으로 안내합니다.")
    toward = f"{origin['walk_dir']}으로 " if origin.get("walk_dir") else ""
    if origin["far"]:
        km = round(origin["walk_m"] / 1000, 1)
        facts["origin_km"], facts["origin_walk_min"] = km, origin["walk_min"]
        lines.append(f"⚠️ 현재 위치에서 가장 가까운 정류장({origin['stop']})까지 {toward}약 {km}km"
                     f"(걸어서 약 {origin['walk_min']}분)라 걷기에는 멉니다. 그 정류장에서 타는 경로로 안내하고,"
                     " 정류장까지 가는 시간은 아래 소요 시간에 넣지 않았습니다.")
    elif origin["walk_m"]:
        facts["origin_walk_m"], facts["origin_walk_min"] = origin["walk_m"], origin["walk_min"]
        lines.append(f"📍 현재 위치에서 가장 가까운 정류장은 {origin['stop']}입니다 ({toward}약 {origin['walk_m']}m, 걸어서 약 {origin['walk_min']}분)."
                     " 경로마다 타는 정류장이 다를 수 있어, 걷는 거리는 아래 🚶 줄에 따로 적었습니다.")

    same_name_notes = [
        (f"ℹ️ '{asked or place['stop']}'(으)로 찾은 정류장이 멀리 떨어진 여러 곳에 있어, 현재 위치에서 가까운 {place['stop']}(으)로 안내합니다."
         if place.get("picked_by") == "location" else
         f"ℹ️ '{asked or place['stop']}'(으)로 찾은 정류장이 멀리 떨어진 여러 곳에 있어, {other}에서 가까운 곳부터 찾아 {place['stop']}(으)로 안내합니다.")
        for place, asked, other in ((origin, slots.get("origin"), "도착지"), (dest, slots.get("destination"), "출발지"))
        if place.get("ambiguous")]
    lines += same_name_notes
    walk = result.get("walk_only")
    if walk:
        facts["walk_only"] = walk
        start = "현재 위치" if here else origin["stop"]
        # 어느 정류장으로 잡았는지 알리는 줄은 남김: 다른 곳에 있는 사용자가 "바로 근처"를 그대로 믿지 않게 (이슈 #22)
        lines = [f"🧭 {start} → {dest['stop']}", *([history_note] if history_note else []), *same_name_notes,
                 (f"🚶 가까운 거리입니다. 걸어서 약 {walk['walk_m']}m(약 {walk['walk_min']}분)입니다." if options else
                  f"🚶 바로 근처입니다. 걸어서 약 {walk['walk_m']}m(약 {walk['walk_min']}분)라 버스를 탈 필요가 없습니다.")
                 if walk["walk_m"] else "📍 이미 도착 정류장에 있습니다. 버스를 탈 필요가 없습니다."]
        if not options:
            return args, "\n".join(lines), [], {**facts, "data": result}
        # 정류장 이름으로 출발했으면 버스 경로도 함께: 걸을 거리는 직선거리라 실제로는 못 걷는 길일 수 있음 (이슈 #22)
        lines.append("🚌 걸을 거리는 직선거리 기준입니다. 다리·고가처럼 걸어서 건널 수 없는 길이면 아래 버스 경로를 이용하세요.")
    if not options:
        lines.append("😢 두 정류장을 잇는 경로를 찾지 못했습니다 (직행·환승 한 번 기준).")
        if result.get("not_running"):
            lines.append(f"🌙 {result['hour']}시에는 이 구간을 잇는 노선이 다니지 않습니다 (막차가 지났거나 첫차 전). "
                         "다른 시간으로 다시 물어보세요.")
        return args, "\n".join(lines), [], {**facts, "data": result}

    for number, option in enumerate(options, start=1):
        kind = "직행" if option["kind"] == "direct" else "환승"
        tag = " · 가장 빠름" if option["fastest"] else ""
        tag += " · 덜 붐빔" if option["least_crowded"] and not option["fastest"] else ""
        parts = [f"{name} 약 {option[key]}분" for name, key in (("걷기", "walk_min"), ("기다림", "wait_min"), ("버스", "ride_min"))
                 if option.get(key)]
        split = f" ({' + '.join(parts)})" if len(parts) > 1 else ""
        lines.append(f"{'🚌' if option['kind'] == 'direct' else '🔁'} {number}안 {kind} · 약 {option['total_min']}분{split}{tag}")
        previous = "현재 위치" if here else origin["stop"]       # 걷기 시작하는 곳 (갈아탈 때는 앞 구간에서 내린 정류장)
        for leg in option["legs"]:
            crowd = (f", 혼잡도 {_floor2(leg['congestion'])}({leg['level']}) {LEVEL_MARK.get(leg['level'], '')}"
                     if leg["congestion"] is not None else ", 혼잡도 예측 없음")
            # 걷는 구간은 버스 줄과 따로 한 줄씩: 어디서 어디까지, 어느 쪽으로, 몇 m, 몇 분
            if leg["walk_m"]:
                lines.append(_walk_line(previous, leg["board"]["name"], leg["walk_m"], leg.get("board_walk_min"), leg.get("walk_dir")))
            previous = leg["alight"]["name"]
            distance = f"({_short(leg['distance_km'])}km)" if leg.get("distance_km") else ""
            start_hour = leg.get("start_hour")   # 키 누락·None(예측 없는 노선) 모두 안전
            basis = (" " + GUIDE_START_HOUR_NOTE.format(hour=start_hour)
                     if start_hour is not None and start_hour != result["hour"] else "")
            lines.append(
                f"   {leg['route']}번: {leg['board']['name']} → {leg['alight']['name']}"
                f" · 정류장 {leg['stops']}개{distance} · 약 {leg['ride_min']}분 · 배차간격 약 {_short(leg['interval_min'])}분{crowd}{basis}"
            )
            if leg.get("exit_walk_m"):
                lines.append(_walk_line(leg["alight"]["name"], dest["stop"], leg["exit_walk_m"], leg.get("exit_walk_min"), leg.get("exit_walk_dir")))
        facts["options"].append({
            "total_min": option["total_min"],
            "walk_min": option.get("walk_min"), "wait_min": option.get("wait_min"), "ride_min": option.get("ride_min"),
            "legs": [{k: leg[k] for k in ("route", "stops", "walk_m", "board_walk_min", "exit_walk_m", "exit_walk_min", "ride_min",
                                          "distance_km", "interval_min", "congestion", "start_hour")
                      if k in leg}
                     | {"board": leg["board"]["name"], "alight": leg["alight"]["name"]} for leg in option["legs"]],
        })

    rec = None if walk else result["recommendation"]      # 걸어갈 수 있는 거리면 버스 경로 가운데 하나를 추천하지 않음
    if rec:
        number = rec["index"] + 1
        facts["recommended_no"] = number
        if rec["reason"] == "less_crowded":
            facts["slower_by_min"] = rec["slower_by_min"]
            lines.append(f"👉 추천은 {number}안입니다. 약 {rec['slower_by_min']}분 더 걸리지만 덜 붐빕니다.")
        else:
            lines.append(f"👉 추천은 {number}안입니다. 가장 빨리 도착합니다.")
    lines.append("ℹ️ 버스만 안내합니다(지하철 제외). 시간은 버스 시간표 기준이라 실제 교통 상황에 따라 달라질 수 있습니다.")
    if any(leg["walk_m"] or leg.get("exit_walk_m") for option in options for leg in option["legs"]):
        lines.append(f"🚶 걷는 거리는 직선거리, 걷는 시간은 분당 {GUIDE_WALK_M_PER_MIN}m 기준이라 실제 길에서는 더 걸릴 수 있습니다.")
    return args, "\n".join(lines), [], {**facts, "data": result}


def _simulate(adapter: DomainAdapter, slots: dict, **_) -> tuple[dict, str, list[dict], dict]:
    args = {k: slots[k] for k in ("route", "date", "hour", "interval")}
    r = adapter.simulate(dict(args))
    cur, sim, fleet, peak = r["current"], r["simulated"], r["fleet"], r["peak_segment"]
    facts = {"route": r["route"], "date": r["date"], "hour": r["hour"], "current": cur, "simulated": sim,
             "fleet": fleet, "peak_from": peak["from_name"], "level": sim["level"]}
    lines = [
        f"🔧 {r['route']}번 {r['date']} {r['hour']}시에 배차간격을 약 {_short(cur['interval'])}분에서 {_short(sim['interval'])}분으로 바꾸면",
        f"{LEVEL_MARK.get(sim['level'], '')} 가장 붐비는 구간({peak['from_name']} 부근)의 혼잡도가 "
        f"{_floor2(cur['max_congestion'])} → {_floor2(sim['max_congestion'])}({sim['level']})로 바뀝니다.",
        f"🚌 시간당 운행은 {_short(cur['trips_per_hour'])}회 → {_short(sim['trips_per_hour'])}회, "
        f"필요한 버스는 {fleet['buses_needed_before']}대 → {fleet['buses_needed']}대입니다."
        + (f" (인가 {fleet['authorized_buses']}대)" if fleet.get("authorized_buses") is not None else ""),
    ]
    if fleet.get("over"):
        lines.append("⚠️ 필요한 버스가 인가대수를 넘습니다.")
    lines.append("📝 승객 수는 그대로라고 가정한 계산입니다. 최종 결정은 담당자 검토가 필요합니다.")
    return args, "\n".join(lines), [], facts


def _optimize(adapter: DomainAdapter, slots: dict, **_) -> tuple[dict, str, list[dict], dict]:
    args = {"date": slots["date"], "hours": slots["hours"]}
    r = adapter.optimize(dict(args))
    kpi, plan = r["kpi"], r["plan"]
    changed = sorted((p for p in plan if p["change"] != 0), key=lambda p: -abs(p["change"]))[:OPTIMIZE_TOP_CHANGES]
    facts = {"date": r["date"], "hours": args["hours"], "kpi": kpi, "top": changed, "binding": r["binding"]}
    span = f"{args['hours'][0]}시" if len(args["hours"]) == 1 else f"{args['hours'][0]}~{args['hours'][-1]}시"
    lines = [
        f"🧮 {r['date']} {span} 전 노선 배차 최적화 결과입니다.",
        f"🔴 붐비는 노선·시간대는 {kpi['overcrowded_before']}곳 → {kpi['overcrowded_after']}곳으로 줄어듭니다.",
        f"🚌 운행횟수는 모두 {kpi['total_trips_before']}회 → {kpi['total_trips_after']}회 "
        f"(늘리는 곳 {kpi['increased']}곳, 줄이는 곳 {kpi['decreased']}곳)입니다.",
    ]
    for p in changed:
        lines.append(f"   {ACTION_MARK.get(p['action'], '')} {p['route']}번 {p['hour']}시: {p['current_trips']}회 → {p['recommended_trips']}회")
    if r["binding"]:
        lines.append("⚠️ 버스가 모자라 더 늘리지 못한 곳: " + ", ".join(r["binding"][:OPTIMIZE_TOP_CHANGES]))
    if r.get("cut_notice"):
        lines.append(f"ℹ️ {r['cut_notice']}")
    lines.append("📝 자세한 표는 '배차 계획' 화면에서 볼 수 있습니다. 최종 결정은 담당자 검토가 필요합니다.")
    return args, "\n".join(lines), [], facts


def _hourly_run(by_hour: dict | None) -> dict | None:
    """노선 정보의 출발 시각별 한 바퀴 운행시간 → 답변에 쓰는 범위·가장 긴 출발 시각 (실측이 있는 시각만, PR #45 후속)"""
    measured = [(h, m) for h, m in enumerate((by_hour or {}).get("minutes") or []) if m is not None]
    if not measured:
        return None
    peak_hour, longest = max(measured, key=lambda x: (x[1], -x[0]))     # 같은 값이면 이른 시각
    month_day = {k: f"{by_hour[k][5:7]}/{by_hour[k][8:10]}" for k in ("date", "asof")}   # "2026-11-08" → "11/08"
    return {"min": min(m for _, m in measured), "max": longest, "peak_hour": peak_hour, **month_day,
            "weeks": by_hour["weeks"], "filled_hours": by_hour.get("filled_hours")}


def _route_info(adapter: DomainAdapter, slots: dict, today: dt.date | None = None, **_) -> tuple[dict, str, list[dict], dict]:
    args = {"route": slots["route"]}
    r = adapter.route_info(dict(args), today=today)     # 대화의 '지금'으로 계획 날짜를 고름 (PR #61 리뷰 LOW 2)
    facts = dict(r)
    # 시간대별 운행시간 표가 있으면 출발 시각별 한 바퀴도 알림: 그 계획 날짜의 시뮬레이션·최적화 화면 "한 바퀴 N분"과 같은 값 (PR #45 후속)
    hourly = _hourly_run(r.get("run_by_hour"))
    kind = " · ".join(x for x in (r.get("route_type"), r.get("company")) if x)
    lines = [f"🚌 {r['route']}번" + (f" ({kind})" if kind else "")]
    if r.get("start") and r.get("end"):
        length = f" · 약 {_short(r['distance_km'])}km" if r.get("distance_km") else ""
        lines.append(f"📍 {r['start']} ↔ {r['end']} · 정류장 {r['stops_count']}개{length}")
    if r.get("first_bus") and r.get("last_bus"):
        lines.append(f"⏰ 첫차 {r['first_bus']} · 막차 {r['last_bus']}")
    if r.get("interval_weekday") is not None:
        line = f"⏱️ 평일 배차간격 약 {_short(r['interval_weekday'])}분"
        if r.get("min_interval") is not None and r.get("max_interval") is not None:
            line += f" (시간대에 따라 {_short(r['min_interval'])}~{_short(r['max_interval'])}분)"
        lines.append(line)
    extra = []
    if r.get("run_minutes") is not None:
        extra.append(f"한 바퀴 약 {_short(r['run_minutes'])}분" + (" (노선 기본값)" if hourly else ""))
    if r.get("authorized_buses") is not None:
        extra.append(f"인가대수 {_short(r['authorized_buses'])}대" + (" (추정)" if r.get("authorized_estimated") else ""))
    if extra:
        lines.append("🚏 " + " · ".join(extra))
    if hourly:
        facts["run_range"] = hourly        # 답변 숫자 확인(verify_numbers)의 근거
        span = (f"약 {hourly['min']}분" if hourly["min"] == hourly["max"]
                else f"약 {hourly['min']}~{hourly['max']}분, 가장 긴 때 {hourly['peak_hour']}시 출발")
        # 범위·가장 긴 시각은 실측이 있는 시각만 봄. 출발이 있는데 실측이 없는 시각은 계획이 노선 기본값을 씀.
        # 버스가 없는 시각(새벽)은 세지 않음 (PR #61 리뷰 LOW 1). 그날 계획을 못 읽어 모르면(None) 일반 안내
        filled = hourly["filled_hours"]
        gap = (", 실측 없는 시각은 노선 기본값" if filled is None
               else f", 실측 없는 {'·'.join(str(h) for h in filled)}시는 노선 기본값" if filled else "")
        lines.append(f"⏳ 평일 출발 시각별 한 바퀴: {span} ({hourly['date']} 계획에 쓰는 값 · "
                     f"{hourly['asof']} 기준 최근 {hourly['weeks']}주 실측 중앙값{gap})")
    if r.get("key_stops"):
        lines.append("🗺️ 주요 정류장: " + " → ".join(r["key_stops"]))
    if r.get("predicted") is False:
        lines.append("ℹ️ 이 노선은 승객 수·혼잡도 예측을 하지 않습니다. 기본 정보만 안내합니다.")
    return args, "\n".join(lines), [], facts


def _drift_review(drift_reviews, check_id: str) -> dict | None | bool:
    """가장 최근 점검의 담당자 결정. 결정이 있으면 dict, 아직 없으면 False, 모르면 None (함수 없음·DB 꺼짐·읽기 실패)"""
    if drift_reviews is None:
        return None
    try:
        reviews = drift_reviews([check_id])
    except Exception as error:      # 결정은 덧붙이는 정보라 못 읽어도 점검 결과는 답함
        logger.warning("재학습 결정 조회 실패: %s", error)
        return None
    if reviews is None:
        return None
    return reviews.get(check_id) or False


def _drift(adapter: DomainAdapter, drift_reviews=None, **_) -> tuple[dict, str, list[dict], dict]:
    """예측 오차 점검 결과를 문장으로. 판정은 점검 기능이 한 것을 그대로 읽고, 승인·반려는 하지 않음 (결정은 화면에서 사람이).
    drift_reviews: 점검 id 목록 → {id: 결정}을 주는 함수 (서버가 DB를 읽어 넘김, DB가 꺼져 있으면 None을 줌).
    있으면 가장 최근 점검의 결정(승인·보류·반려)을 읽어 답에 넣음 (PR #50 리뷰 M3)"""
    args = {"limit": CHAT_DRIFT_WEEKS}
    result = adapter.drift(dict(args))
    items = result["items"]
    if not items:
        return args, ("🩺 아직 예측 오차 점검 결과가 없습니다. 'python scripts/check_drift.py'로 점검을 먼저 돌려야 합니다."), [], {"items": 0}
    latest, window, m = items[0], items[0]["window"], items[0]["metrics"]
    verdict = latest["verdict"]
    facts = {"id": latest["id"], "window": window, "verdict": verdict, "reference_mae": latest["reference_mae"],
             "metrics": {k: m.get(k) for k in ("stop_hour_mae", "baseline_mae", "p90_coverage_pct", "mae_ratio")},
             "checks": latest["checks"], "reasons": latest["reasons"], "next_steps": latest["next_steps"],
             "rules": result["rules"], "weeks": len(items),
             # 답변에 그대로 옮기는 글 속의 숫자("3주 이상", "P90")도 근거에 둠 (숫자 검증이 지어낸 숫자로 보지 않게)
             "caution": latest["caution"], "terms": "P90",
             "step_numbers": list(range(1, len(latest["next_steps"]) + 1))}
    lines = [f"{DRIFT_MARK.get(verdict, '')} {window['start']} ~ {window['end']} 예측 점검({latest['kind_label']}) 결과는 "
             f"'{DRIFT_VERDICT.get(verdict, verdict)}'입니다."]
    # 평가 기준 오차가 비면(None) 비율 문장을 빼고 넘어감. 지금 drift.judge는 늘 숫자를 넣음 (이슈 #75-4)
    if m.get("stop_hour_mae") is not None and m.get("mae_ratio") is not None and latest.get("reference_mae") is not None:
        lines.append(f"📏 정류장·시간대 평균 오차는 {m['stop_hour_mae']:.2f}명으로, 평가 때({latest['reference_mae']:.2f}명)의 "
                     f"{m['mae_ratio']:.2f}배입니다 (기준 {_short(result['rules']['mae_ratio'])}배 이하).")
    if m.get("baseline_mae") is not None:
        lines.append(f"📊 같은 기간 작년 같은 요일 값으로 본 오차는 {m['baseline_mae']:.2f}명입니다.")
    if m.get("p90_coverage_pct") is not None:
        lines.append(f"🎯 실제 승객이 상한(P90) 이하였던 비율은 {m['p90_coverage_pct']:.1f}%입니다 "
                     f"(기준 {_short(result['rules']['p90_coverage_min'])}% 이상).")
    lines += [f"🔎 {reason}" for reason in latest["reasons"]]
    lines += [f"   {number}. {step}" for number, step in enumerate(latest["next_steps"], start=1)]
    if len(items) > 1:
        counts = {v: sum(i["verdict"] == v for i in items) for v in DRIFT_VERDICT}
        facts["recent"] = counts
        parts = [f"{DRIFT_VERDICT[v]} {n}번" for v, n in counts.items() if n]
        lines.append(f"🗓️ 최근 점검 {len(items)}번: {' · '.join(parts)}")
    lines.append(f"ℹ️ {latest['caution']}")
    review = _drift_review(drift_reviews, latest["id"])
    if review:
        facts["review"] = review          # 결정 시각·사유 속 숫자도 근거로 (숫자 검증)
        who = " · ".join(x for x in (review.get("reviewer"), (review.get("reviewed_at") or "")[:16]) if x)
        line = f"🧑‍💼 이 점검에 대한 담당자 결정: {DRIFT_REVIEW.get(review['status'], review['status'])}" + (f" ({who})" if who else "")
        note = " ".join((review.get("note") or "").split())     # 여러 줄로 쓴 사유도 답의 한 줄로
        lines.append(line + (f" — 사유: {note}" if note else ""))
    elif review is False and verdict == "retrain":
        lines.append("⏳ 아직 담당자 결정이 없습니다.")
    lines.append("📝 재학습할지는 담당자가 '분석' 화면의 모델 점검 패널에서 승인·보류·반려로 정합니다. 챗봇은 결정하지 않습니다.")
    return args, "\n".join(lines), [], facts


HANDLERS = {"predict": _predict, "advise": _advise, "ask": _ask, "guide": _guide, "route_info": _route_info,
            "simulate": _simulate, "optimize": _optimize, "drift": _drift}


# --- LLM이 덧붙이는 한 줄의 확인 (이슈 #21) ---
# 예전에는 LLM이 문장 틀 답변을 통째로 다시 쓰고 same_numbers·keeps_meaning이 틀린 문장을 걸렀음. 금지어 방식이라
# "증차는 시기상조입니다"·"3,133명에 못 미칩니다"처럼 낱말만 바꾼 틀린 문장이 계속 통과했음 (변형 18개 중 14개).
# 지금은 숫자·권고·혼잡 단계가 든 답변을 문장 틀 그대로 내보내고, LLM의 한 줄에는 그런 말이 **아예 없어야** 함.
# 틀린 말을 골라내는 대신 판단·수량을 말할 수 있는 낱말을 통째로 막으므로, 맞는 말도 걸리지만 틀린 결론은 실을 수 없음.
_NOTE_FORBID_RE = re.compile(
    r"\d|[두세네몇]\s?배|절반|[일이삼사오육칠팔구십백천만]+\s?(?:명|회|대|분|시|퍼센트)"      # 숫자
    r"|증차|감차|유지|단축|늘[리려릴어]|줄[이여일어]|배차\s?간격|간격|권고|권장|추천"            # 권고
    r"|여유|보통|혼잡|붐[비빕벼빌]|한산|한가|널널|쾌적"                                          # 혼잡 단계
    r"|버스|차량|운행|승객|승차|대수"                                                            # 수량의 대상
    r"|많|적[다습은게어지]|높|낮|증가|감소|급증|급감|부족|충분|초과|미만|이상|이하|최대|최소|넘[습는어]|미치"   # 많고 적음
    r"|전망|예상|예측|것입니다|겁니다|필요\s?없|않아도|안\s해도"                                # 전망·결론
    r"|[一-鿿぀-ヿ]")                                                          # 한자·일본어 글자가 섞인 문장 (작은 모델이 가끔 냄)
_NOTE_ENDS = (".", "요", "다", "!", "?")


def safe_note(note: str) -> bool:
    """LLM이 덧붙인 한 줄에 숫자·권고·혼잡·수량·전망을 말하는 낱말이 없으면 True"""
    note = note.strip()
    return (bool(note) and len(note) <= CHAT_NOTE_MAX and "\n" not in note and "�" not in note
            and note.endswith(_NOTE_ENDS) and not _NOTE_FORBID_RE.search(note))


def _note(llm: str, message: str, template: str, facts: dict) -> str | None:
    """문장 틀 답변 아래에 붙일 한 줄을 LLM이 씀. 확인을 통과하지 못하면 None (문장 틀 답변만 내보냄)"""
    shown = {k: v for k, v in facts.items() if k != "data"}
    user = f"[기능 결과]{chr(10)}{json.dumps(shown, ensure_ascii=False)}{chr(10)}{chr(10)}[기본 답변]{chr(10)}{template}{chr(10)}{chr(10)}[질문]{chr(10)}{message}"
    try:
        answer = llm_module.generate(llm, CHAT_NOTE_SYSTEM_MESSAGE, user).strip()
    except LLMConfigError:
        raise
    except Exception as error:      # 모델 로드 실패·메모리 부족 등: 문장 틀 답변으로 계속
        logger.warning("챗봇 LLM 문장 작성 실패, 문장 틀 답변 사용: %s", error)
        return None
    return answer if safe_note(answer) else None


# ==================================================
# 5. 실행
# ==================================================

# --- 키워드 규칙이 모르는 질문을 LLM에게 물어 기능 고르기 (llm_router=true일 때만, 계획서 E-3) ---
# 규칙이 이미 기능을 골랐으면 묻지 않음 (같은 질문에 늘 같은 기능, 빠른 응답). 규칙이 "모르겠다"일 때만 물음.
# LLM이 하는 일은 이름 하나 고르기뿐: 값(노선·날짜·시간)은 규칙이 뽑고, 숫자는 기능이 계산하고, 값이 빠졌으면 되물음.
# 받아들이는 이름은 아래 목록뿐 (목록 밖·규정·범위 밖·실패는 규칙의 원래 판단으로 돌아감):
#   - 길안내는 뺌: 출발·도착 이름을 뽑으려면 길안내 표현이 문장의 어디에 있는지 알아야 하는데 LLM은 이름만 돌려줌
#   - 규정(ask)은 뺌: 바꿔 쓴 문항에서 LLM이 규정 질문 18개 중 1개만 맞힘 (eval/results/router_qwen1.7b_1.json)
ROUTER_LLM_INTENTS = ("predict", "advise", "simulate", "optimize", "route_info", "drift")


def route_label(text: str) -> str:
    """LLM이 쓴 글에서 기능 이름을 읽음. 기능 목록에 없는 말이거나, 다른 기능 이름이 둘 이상 나오면 'invalid'
    ("not guide but ask"처럼 쓰면 어느 쪽인지 알 수 없음. 예전엔 처음 나온 이름을 답으로 읽음, 이슈 #76-4)"""
    words = text.strip().lower().replace("`", " ").replace(".", " ").replace(":", " ").replace(",", " ").split()
    names = {word for word in words if word in CHAT_ROUTER_TOOLS}
    return names.pop() if len(names) == 1 else "invalid"


def _llm_route(llm: str, message: str) -> str | None:
    """LLM이 고른 기능 (받아들이는 목록 안일 때만). 실패하면 None → 규칙의 판단을 그대로 씀"""
    try:
        label = route_label(llm_module.generate(llm, CHAT_ROUTER_SYSTEM_MESSAGE, message, CHAT_ROUTER_MAX_TOKENS))
    except Exception as error:      # 모델을 못 올렸거나 외부 호출 실패: 기능 선택 때문에 답변이 죽지 않게
        logger.warning("LLM 기능 선택 실패 (규칙의 판단으로 답함): %s", error)
        return None
    return label if label in ROUTER_LLM_INTENTS else None


def _clarify(intent: str, slots: dict, routes: list[str]) -> str | None:
    """꼭 있어야 하는 값이 빠졌으면 되묻는 문장, 다 있으면 None"""
    ask_for = {
        # 노선 정보는 전체 노선을 알고, 예측·권고·시뮬레이션은 예측하는 노선만 가능
        "route": "노선 번호(예: 143번, N13번)" if intent == "route_info" or not routes else f"노선(가능: {', '.join(routes)})",
        "date": "날짜(예: 내일, 11월 20일)",
        "hour": "시간(예: 오후 3시)",
        "interval": "바꿔 볼 배차간격(예: 5분)",
        "hours": "시간대(예: 8시, 7시부터 9시)",
    }
    missing = [ask_for[k] for k in REQUIRED.get(intent, ()) if k not in slots]
    return f"🙋 다음 값을 알려 주세요: {' · '.join(missing)}" if missing else None


def run(adapter: DomainAdapter, message: str, history: list[dict] | None = None,
        llm: str = "qwen", embedding: str = "bge", use_llm: bool = False,
        location: dict | None = None, now: dt.datetime | None = None, role: str = "citizen",
        llm_router: bool = False, drift_reviews=None) -> dict:
    """location: 화면에서 보낸 현재 위치 {"lat", "lng"} (길안내에 사용). now: 테스트에서 '지금'을 고정할 때.
    role: 문서 열람 역할 (규정 검색에 전달). drift_reviews: 재학습 결정을 읽는 함수 (`_drift` 참고, 없으면 결정은 말하지 않음)"""
    t0 = time.time()
    now = now or dt.datetime.now()
    today = now.date()
    routes = adapter.targets()
    names = adapter.route_names()
    message = message.strip()

    # 이전 질문의 값과 의도를 이어 씀: "그럼 4시는?" → 앞에서 말한 노선·날짜 유지
    slots: dict = {}
    places: dict = {}
    guide_time: dict = {}        # 길안내 질문에서 말한 날짜·시간 (다른 기능의 날짜·시간과 섞지 않음)
    previous_intent = None
    for turn in history or []:
        if turn.get("role") != "user":
            continue
        past = extract(turn["content"], routes, today, names)
        past_intent = classify(turn["content"], "route" in past)
        if past_intent == "guide":
            places.update(extract_places(turn["content"]))
            guide_time.update({k: past[k] for k in ("date", "hour") if k in past})
            past = {}                                 # 길안내 문장 속 숫자·시간은 다른 기능으로 이어 쓰지 않음
        elif previous_intent == "guide" and past_intent is None and not past and _guide_pending(places, location):
            _fill_place(places, turn["content"])      # 되묻기에 정류장 이름만 답한 경우
        elif past_intent is None and not (past and _is_followup(turn["content"])):
            continue                                  # 버스와 무관한 말은 이어 쓰지 않음
        slots.update(past)
        previous_intent = past_intent or previous_intent
    current = extract(message, routes, today, names)
    slots.update(current)

    intent = classify(message, "route" in current)
    followup = _is_followup(message)
    said: dict = {}          # 이번 질문에서 직접 말한 출발·도착
    if intent == "guide":
        said = extract_places(message)
        places.update(said)
    elif intent is None and previous_intent == "guide" and not current and _guide_pending(places, location) \
            and _looks_like_place(message):
        intent = "guide"                              # 길안내 되묻기에 정류장 이름으로 답한 경우 ("고속버스터미널")
        _fill_place(places, message)
    elif intent is None and current and previous_intent and followup:
        intent = previous_intent                      # 값만 말한 경우: "그럼 4시는?", "160번은?"
    routed_by = "rule"
    if intent is None:
        picked = _llm_route(llm, message) if llm_router else None
        if picked:
            intent, routed_by = picked, "llm"         # 규칙이 모르는 표현: LLM이 고른 기능으로 (값·계산은 아래에서 그대로)
        else:
            intent = "ask" if _has(message, DOMAIN_WORDS) else "out_of_scope"
    if intent == "route_info" and "route" not in slots and not _has(message, DOMAIN_WORDS):
        intent = "out_of_scope"                       # "묵을 만한 곳을 소개해 줘": 노선도 버스 말도 없으면 노선 질문이 아님 (E-3)
    elif intent in ("predict", "advise"):
        related = _has(message, DOMAIN_WORDS) or "hour" in current or followup
        if "route" not in current and not related:
            intent = "out_of_scope"                   # "점심 메뉴 추천해줘": 앞에서 말한 노선을 붙여 답하지 않음
        elif "route" not in slots:
            if not _has(message, DOMAIN_WORDS):
                intent = "out_of_scope"
            elif "date" not in current and "hour" not in current:
                intent = "ask"                        # 노선·날짜·시간이 없는 일반 질문은 규정에서 찾음

    def done(intent, answer, tools=(), sources=(), verified=None, used_llm=None, rejected=False, data=None):
        return {
            "answer": answer, "intent": intent, "slots": slots, "tools": list(tools), "sources": list(sources),
            "numbers_verified": verified, "llm": used_llm, "llm_rejected": rejected, "data": data,
            "routed_by": routed_by,
            "elapsed_sec": round(time.time() - t0, 2), "needs_review": True,
        }

    if intent == "out_of_scope":
        return done(intent, OUT_OF_SCOPE_ANSWER)
    if intent == "optimize" and "hours" not in slots and "hour" in slots:
        slots["hours"] = [slots["hour"]]              # 시간대 하나만 말한 경우

    if intent == "guide":
        # 길안내는 '지금'이 기본: 길안내 질문에서 날짜·시간을 말하지 않았으면 오늘 이 시각
        # (앞에서 다른 기능에 물은 "내일 8시"를 가져오지 않음)
        guide_time.update({k: current[k] for k in ("date", "hour") if k in current})
        slots = {"date": guide_time.get("date", today.isoformat()), "hour": guide_time.get("hour", now.hour)}
        if places.get("destination"):
            slots["destination"] = places["destination"]
        # 출발지 우선순위: ① 이번 질문에서 말한 정류장 ② 이번 질문의 "여기서·내 위치에서" ③ 켜 둔 현재 위치
        #                 ④ 앞 대화에서 말한 정류장 (이때는 답변에 그 사실을 적음)
        wants_here = bool(said.get("from_here")) or (not said.get("origin") and places.get("from_here") and not places.get("origin"))
        if said.get("origin"):
            slots["origin"] = said["origin"]
            if location:      # 같은 이름의 정류장이 여러 곳일 때 사용자와 가까운 곳을 고르는 데만 씀 (출발지는 말한 정류장)
                slots["lat"], slots["lng"] = location["lat"], location["lng"]
        elif wants_here or location:
            if location:
                slots["lat"], slots["lng"] = location["lat"], location["lng"]
            else:
                places["from_here"] = True
                places.pop("origin", None)
        elif places.get("origin"):
            slots["origin"] = places["origin"]
            slots["origin_from_history"] = True
        if "destination" not in slots:
            return done("clarify", "🙋 어디로 가시나요? 도착 정류장 이름을 알려 주세요. (예: 종로3가역 어떻게 가?)")
        if "origin" not in slots and "lat" not in slots:
            if places.get("from_here"):
                slots["from_here"] = True     # 화면이 이 값을 보고 현재 위치를 얻어 다시 물음
                return done("clarify", "📍 현재 위치가 필요합니다. '현재 위치 사용'을 켜거나 출발 정류장 이름을 알려 주세요.")
            return done("clarify", "🙋 어디에서 출발하시나요? 출발 정류장 이름을 알려 주시거나 '현재 위치 사용'을 켜 주세요.")
    elif question := _clarify(intent, slots, routes):
        return done("clarify", question)
    try:
        args, answer, sources, facts = HANDLERS[intent](
            adapter, slots=slots, message=message, llm=llm, embedding=embedding, use_llm=use_llm, role=role, today=today,
            drift_reviews=drift_reviews)
    except (HTTPException, InvalidRequest, ValidationError) as error:
        # 없는 노선·범위를 벗어난 날짜 등: 기능이 알려 준 이유를 그대로 답함
        keys = REQUIRED.get(intent) or ("origin", "destination", "lat", "lng", "date", "hour")
        args = {k: slots[k] for k in keys if k in slots} or {"question": message}
        if isinstance(error, HTTPException):
            reason = error.detail
        elif isinstance(error, ValidationError):          # 받을 수 없는 값 (예: 배차간격 0분)
            first = error.errors(include_url=False)[0]
            reason = f"입력값을 확인해 주세요 ({'.'.join(str(x) for x in first['loc'])}: {first['msg']})"
        else:
            reason = str(error)                           # 범위 밖의 배차간격 등
        return done(intent, f"⚠️ {reason}", tools=[{"name": intent, "args": args, "ok": False}])

    tools = [{"name": intent, "args": args, "ok": True}]
    if intent == "ask":
        # 규정 답변의 숫자는 근거 조항 원문에서 오므로 여기서 대조하지 않음 (출처로 확인)
        used_llm = llm if facts.get("llm_answer") else None
        return done(intent, answer, tools, sources, verified=None, used_llm=used_llm)

    data = facts.get("data")          # 길안내 결과 전체 (화면이 지도에 그림)
    evidence = {k: v for k, v in facts.items() if k != "data"}
    # 답변은 항상 문장 틀 그대로. use_llm이면 그 아래에 LLM이 쓴 확인 사항 한 줄만 붙이고, 확인을 못 넘으면 붙이지 않음
    verified = verify_numbers(answer, evidence, slots)
    if use_llm and CHAT_NOTE_ENABLED and intent in ("predict", "advise"):   # 길안내·노선 정보는 줄 단위 목록이라 붙이지 않음
        note = _note(llm, message, answer, evidence)
        if note:
            return done(intent, f"{answer}\n{CHAT_NOTE_MARK} {note}", tools, sources, verified=verified, used_llm=llm, data=data)
        return done(intent, answer, tools, sources, verified=verified, rejected=True, data=data)
    return done(intent, answer, tools, sources, verified=verify_numbers(answer, evidence, slots), data=data)


_FOLLOWUP_SLOT_RES = (_ISO_DATE_RE, _KOR_DATE_RE, _SLASH_DATE_RE, _WEEKDAY_RE, _HOUR_RANGE_RE, _HOUR_RE, _CLOCK_RE, _INTERVAL_RE,
                      re.compile(r"[0-9A-Za-z가-힣\-]*\d[0-9A-Za-z\-]*\s*번"))
FOLLOWUP_FILLERS = ("그럼", "그러면", "그리고", "그때", "그날", "어때", "어떄", "어떤가", "출근", "퇴근", "시간", "오전", "오후",
                    "아침", "저녁", "새벽", "밤", "낮") + tuple(RELATIVE_DAYS)
FOLLOWUP_MAX_LEFT = 6      # 값과 군말을 지운 뒤 남은 말이 이보다 길면 새 주제의 문장으로 봄


def _is_followup(message: str) -> bool:
    """값만 바꿔 다시 묻는 짧은 말인지: "그럼 4시는?", "160번은?", "내일은 어때?" (새 주제의 문장은 False)"""
    text = message
    for pattern in _FOLLOWUP_SLOT_RES:
        text = pattern.sub(" ", text)
    for word in sorted(FOLLOWUP_FILLERS, key=len, reverse=True):
        text = text.replace(word, " ")
    left = re.sub(r"[\s?!.,~은는이가을를도요에엔면]", "", text)
    # 아무것도 안 남거나("그럼 4시는?"), 남은 말이 예측·권고를 묻는 짧은 말일 때만 ("그럼 4시는 붐벼?").
    # "오늘 날씨 어때?"처럼 다른 주제의 말이 남으면 이어 묻기가 아님
    return not left or (len(left) <= FOLLOWUP_MAX_LEFT and _has(left, PREDICT_WORDS + ADVISE_WORDS))


def _guide_pending(places: dict, location: dict | None) -> bool:
    """길안내가 출발이나 도착을 되물은 상태인지 (둘 다 정해졌으면 False)"""
    has_origin = bool(places.get("origin") or places.get("from_here") or location)
    return "destination" not in places or not has_origin


def _looks_like_place(text: str) -> bool:
    """되묻기에 대한 답으로 볼 만한 짧은 말 (정류장 이름)"""
    return len(text) <= 30 and len(text.split()) <= 3


def _fill_place(places: dict, text: str) -> None:
    """정류장 이름만 답한 문장을 빠진 자리(도착 → 출발 순)에 넣음"""
    name = text.strip().rstrip("?.!요")
    if not name:
        return
    if "destination" not in places:
        places["destination"] = name
    elif "origin" not in places and "from_here" not in places:
        places["origin"] = name
