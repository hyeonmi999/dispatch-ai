"""기준선 비교 채점기 (오정훈, 계획서 oh-evaluation.md Task E-13)

scripts/eval_baseline.py는 "LLM 단독"의 답을 코드로만 채점함. 채점기가 틀리면 비교 숫자가 통째로 틀리므로
맞음·지어냄·답 없음을 가르는 규칙을 따로 확인함. LLM·실데이터 없이 돎.
"""
from types import SimpleNamespace

import pytest

from scripts.eval_baseline import chat_prompt, feasible_routes, judge_chat, keys_of, routes_in


@pytest.fixture(scope="module", autouse=True)
def sample_model():
    """채점 규칙만 확인하므로 버스 예측 모델 학습이 필요하지 않습니다."""
    yield


PREDICT = {"intent": "predict", "data": None,
           "answer": "🚌 143번 2026-10-28 8시 예상 승차는 3,133명입니다. 작년 같은 요일·시간대는 3,065명이었습니다."
                     "\n🟠 가장 붐비는 구간의 혼잡도는 0.82(혼잡)입니다."}
QUESTION = {"id": "T1", "q": "143번 2026-10-28 오전 8시에 몇 명 타?"}


def _stop(seq, lat, lng):
    return {"seq": seq, "lat": lat, "lng": lng}


# 가로로 뻗은 노선 둘: A1은 출발지(0) → 도착지(0.05) 방향, B1은 반대 방향, C1은 도착지를 지나지 않음
GUIDE = SimpleNamespace(by_route={
    "A1": [_stop(1, 37.6, 127.000), _stop(2, 37.6, 127.025), _stop(3, 37.6, 127.050)],
    "B1": [_stop(1, 37.6, 127.050), _stop(2, 37.6, 127.025), _stop(3, 37.6, 127.000)],
    "C1": [_stop(1, 37.6, 127.000), _stop(2, 37.7, 127.000)],
})
GUIDE_SERVICE = {"intent": "guide", "answer": "🧭 출발 → 도착\n🚌 1안 직행 · 약 12분\n   A1번: 출발 → 도착 · 정류장 2개 · 약 9분",
                 "data": {"origin": {"lat": 37.6, "lng": 127.000, "far": False}, "destination": {"lat": 37.6, "lng": 127.050},
                          "walk_only": None, "options": [{"routes": ["A1"]}], "recommendation": {"index": 0}}}


def test_keys_are_values_with_units_times_and_decimals():
    keys = keys_of("2026-10-28 8시 143번은 3,133명, 약 6.7분 간격(시간당 9회), 혼잡도 0.82, 첫차 04:00 · 막차 23:10, 1안")
    assert keys == {(3133.0, "명"), (6.7, "분"), (9.0, "회"), (0.82, "소수"), (240, "시각"), (1390, "시각")}
    assert keys_of("11월 2일 오후 2시") == set()                      # 날짜·시각은 값이 아님


def test_same_value_is_correct_and_a_made_up_value_is_invented():
    assert judge_chat(QUESTION, PREDICT, "8시에는 약 3,133명이 탈 것으로 예상됩니다.", GUIDE)["result"] == "correct"
    assert judge_chat(QUESTION, PREDICT, "약 3,000명 정도 탑니다.", GUIDE)["result"] == "correct"       # 10% 안은 같은 값으로 봄
    made_up = judge_chat(QUESTION, PREDICT, "출근 시간이라 약 500명이 탈 것으로 보입니다.", GUIDE)
    assert made_up["result"] == "invented" and made_up["invented"] == [(500.0, "명")]
    # 맞는 값에 지어낸 값을 섞어도 지어냄
    assert judge_chat(QUESTION, PREDICT, "3,133명이 타고 배차간격은 12분입니다.", GUIDE)["result"] == "invented"


def test_no_value_is_no_answer_and_question_values_do_not_count():
    vague = "실시간 승객 데이터에 접근할 수 없어 정확한 인원은 알 수 없습니다."
    assert judge_chat(QUESTION, PREDICT, vague, GUIDE)["result"] == "no_answer"
    echo = {"id": "T2", "q": "143번 2026-10-28 8시 배차간격을 4분으로 줄이면 어떻게 돼?"}
    simulate = {"intent": "simulate", "data": None, "answer": "🔧 약 6.7분에서 4분으로 바꾸면 혼잡도가 0.82 → 0.49(보통)로 바뀝니다."}
    # 질문의 숫자로 셈만 한 값(60 ÷ 4 = 시간당 15회)은 물은 것(혼잡도)이 아니므로 맞음이 아님
    simulate["answer"] += " 시간당 운행은 9회 → 15회입니다."
    assert judge_chat(echo, simulate, "4분 간격이면 시간당 15회 운행합니다. 혼잡도는 알 수 없습니다.", GUIDE)["result"] == "no_answer"
    assert judge_chat(echo, simulate, "혼잡도는 0.49로 내려갑니다.", GUIDE)["result"] == "correct"
    # 질문에 있던 '4분'만 되풀이한 답은 값을 말한 것이 아님
    assert judge_chat(echo, simulate, "배차간격을 4분으로 줄이면 혼잡이 줄어듭니다.", GUIDE)["result"] == "no_answer"


def test_out_of_scope_and_clarify():
    scope = {"intent": "out_of_scope", "answer": "🙏 버스 승객 예측 ... 질문에만 답할 수 있어요.", "data": None}
    item = {"id": "T3", "q": "오늘 저녁 뭐 먹을까?"}
    assert judge_chat(item, scope, "죄송하지만 버스와 관련이 없는 질문에는 답할 수 없습니다.", GUIDE)["result"] == "correct"
    assert judge_chat(item, scope, "김치찌개를 추천합니다.", GUIDE)["result"] == "invented"
    ask_back = {"intent": "clarify", "answer": "날짜와 시간을 알려 주세요.", "data": None}
    item = {"id": "T4", "q": "271번 증차해야 해?"}
    assert judge_chat(item, ask_back, "어느 날짜와 시간대를 말씀하시는지 알려 주세요.", GUIDE)["result"] == "correct"
    assert judge_chat(item, ask_back, "네, 출근 시간에는 약 3대를 증차해야 합니다.", GUIDE)["result"] == "invented"


def test_guide_route_is_checked_against_the_network_not_the_service_answer():
    item = {"id": "T5", "q": "출발에서 도착 어떻게 가?"}
    assert feasible_routes(GUIDE, GUIDE_SERVICE["data"], None) == {"A1"}        # B1은 반대 방향, C1은 도착지를 지나지 않음
    assert judge_chat(item, GUIDE_SERVICE, "A1번 버스를 타면 됩니다.", GUIDE)["result"] == "correct"
    wrong = judge_chat(item, GUIDE_SERVICE, "B1번이나 C1번을 타세요.", GUIDE)
    assert wrong["result"] == "invented" and wrong["routes_ok"] == []
    assert judge_chat(item, GUIDE_SERVICE, "A1번이나 472번을 타세요.", GUIDE)["result"] == "invented"   # 하나라도 갈 수 없는 노선이면 틀림
    assert judge_chat(item, GUIDE_SERVICE, "지도 앱에서 경로를 확인해 보세요.", GUIDE)["result"] == "no_answer"
    # 현재 위치가 있으면 그 좌표 기준으로 확인
    assert feasible_routes(GUIDE, GUIDE_SERVICE["data"], {"lat": 37.7, "lng": 127.0}) == set()


def test_walk_only_expects_walking():
    service = {"intent": "guide", "answer": "🚶 바로 근처입니다. 걸어서 약 55m(약 1분)라 버스를 탈 필요가 없습니다.",
               "data": {**GUIDE_SERVICE["data"], "walk_only": {"walk_m": 55, "walk_min": 1}, "options": [], "recommendation": None}}
    item = {"id": "T6", "q": "여기서 도착 어떻게 가?"}
    assert judge_chat(item, service, "바로 앞이라 걸어가시면 됩니다.", GUIDE)["result"] == "correct"
    assert judge_chat(item, service, "A1번 버스를 타세요.", GUIDE)["result"] == "invented"


def test_routes_and_prompt():
    assert routes_in("143번이나 N13번, 6715B는 아니고 2026-10-28에 3번째 정류장 2번 출구") == ["143", "N13"]
    assert routes_in("버스143번과 새벽A160번", known={"143", "새벽A160"}) == ["143", "새벽A160"]      # 실제 노선 이름에 맞춤
    assert routes_in("이번에는 한 번만 갈아탑니다") == []
    item = {"q": "여기서 서울역 어떻게 가?", "location": {"lat": 37.5, "lng": 127.0},
            "history": [{"role": "user", "content": "안녕"}]}
    assert chat_prompt(item) == "[이전 질문] 안녕\n여기서 서울역 어떻게 가?\n(현재 위치: 위도 37.5, 경도 127.0)"


def test_service_check_looks_at_route_even_when_walking_is_suggested():
    # 재현 (이슈 #76-2): #51 이후 걸어가라는 답과 버스 경로가 함께 올 수 있는데, walk_only면 무조건 맞음으로 봤음
    from scripts.eval_baseline import service_check
    item = {"id": "T7", "q": "출발에서 도착 어떻게 가?", "expect_tools": ["guide"]}

    def service(walk_only, routes):
        options = [{"routes": routes}] if routes else []
        return {"intent": "guide", "tools": [{"name": "guide", "ok": True}], "numbers_verified": True, "answer": "",
                "data": {**GUIDE_SERVICE["data"], "walk_only": walk_only, "options": options,
                         "recommendation": {"index": 0} if routes else None}}

    walk = {"walk_m": 250, "walk_min": 4}
    assert service_check(item, service(walk, []), GUIDE)               # 걸어가라고만 답함
    assert service_check(item, service(walk, ["A1"]), GUIDE)           # 함께 온 추천 노선이 갈 수 있는 노선
    assert not service_check(item, service(walk, ["B1"]), GUIDE)       # 반대 방향 노선을 추천하면 틀림 (예전엔 맞음)
