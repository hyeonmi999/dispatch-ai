"""
기준선 비교: "LLM 단독" 대 이 서비스 (계획서 oh-evaluation.md Task E-13)

묻는 것: 같은 질문을 **기능·검색 없이 LLM에만** 물으면 얼마나 맞게 답하는가.
평가 기준(기말 프로젝트)의 "기준선(GPT 단독 등)과의 비교"에 쓰는 값.

1) 챗봇 (chat): 문제집 45문항 (F-33 15문항 + 추가 30문항)
   - 이 서비스: 질문을 보고 기능(예측·권고·시뮬레이션·최적화·길안내·노선 정보)을 불러 그 결과로 답함
   - LLM 단독: 같은 질문을 LLM에 그대로 물음 (기능 결과 없음)
   - 채점 (코드로만. 사람이 읽어 판단하지 않음)
       맞음       : 기능 결과와 같은 값을 말했고 지어낸 값이 없음. 길안내는 말한 노선이 실제로 그 두 곳을 차례로 지나는지를 노선 자료로 확인
       지어냄     : 기능 결과에 없는 값(명·분·회·대·혼잡도·시각)이나 실제로는 그렇게 갈 수 없는 노선을 말함
       답 없음    : 값을 말하지 않음 (모른다고 하거나 일반론)
     규정 질문(ask)은 여기서 빼고 2)에서 비교함
2) 법규 (rag): 문제집 40문항 (F-32)
   - LLM 단독: 근거 문서를 주지 않고 물음. 채점은 scripts/eval_rag.py의 judge 그대로

LLM 단독의 답을 다른 모델이 쓴 파일로 채점할 수도 있음 (--answers). 그때는 LLM을 부르지 않음.

사용 (서버는 끄고 실행)
  python scripts/eval_baseline.py --name baseline_qwen_1 --today 2026-10-28
  python scripts/eval_baseline.py --name baseline_x --today 2026-10-28 --dump-questions questions.json   # 질문만 뽑음
  python scripts/eval_baseline.py --name baseline_x --today 2026-10-28 --answers answers.json --model-label "..."
결과: eval/results/<이름>.json
"""

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.config import GUIDE_PLACE_M, GUIDE_WALK_M, NOT_FOUND_ANSWER  # noqa: E402
from app.core import agent  # noqa: E402
from scripts.eval_agent import expected_tools  # noqa: E402
from scripts.eval_rag import judge as judge_rag  # noqa: E402

CHAT_FILES = ("eval/agent_eval.json", "eval/agent_eval_extra.json")
RAG_FILE = "eval/rag_eval.json"

# LLM 단독에게 주는 지시문: 역할만 알려 주고, 지어내라고도 거절하라고도 시키지 않음
CHAT_SYSTEM = ("당신은 서울 시내버스 배차 담당자와 시민의 질문에 답하는 한국어 어시스턴트입니다. "
               "오늘은 {today}입니다. 질문에 3~5문장으로 답하세요. 추론 과정은 쓰지 말고 최종 답변만 쓰세요.")
# 법규: 이 서비스의 지시문(app/core/prompts.py RAG_SYSTEM_MESSAGE)에서 [근거]에 관한 규칙만 뺀 것. 모를 때의 말은 같게 둠
RAG_SYSTEM = ("당신은 시내버스 배차 담당자에게 운수 규정을 안내하는 한국어 어시스턴트입니다. "
              "알고 있는 법령·조례 내용으로 답하세요. "
              f"답을 모르면 다른 설명 없이 정확히 '{NOT_FOUND_ANSWER}'라고만 쓰세요. "
              "추론 과정은 쓰지 말고 최종 답변만 3~5문장으로 쓰세요.")

VALUE_UNITS = ("명", "분", "회", "대", "km", "m", "%")     # 답의 내용이 되는 값의 단위 (날짜·시각·노선번호·'1안'은 뺌)
# 기능마다 답의 핵심이 되는 값의 단위. 이 값을 맞혀야 '맞음' (질문의 숫자로 셈만 한 값은 답이 아님:
# "4분 간격이면 시간당 15회"는 60 ÷ 4일 뿐이고, 물은 것은 그때의 혼잡도)
PRIMARY_UNITS = {"predict": ("명",), "advise": ("분", "소수"), "simulate": ("소수",), "optimize": ("회",),
                 "route_info": ("시각", "분", "km")}
PEOPLE_TOLERANCE = 0.10                                    # 승객 수는 10% 안이면 같은 값으로 봄 (LLM 단독에 유리하게)
_TIME_RE = re.compile(r"(?<!\d)(\d{1,2}):(\d{2})(?!\d)")
_ROUTE_RE = re.compile(r"(?<![\d.\-:A-Za-z])([A-Za-z가-힣]{0,3}\d[0-9A-Za-z\-]*)\s*번(?!째|\s*출구)")
_KOREAN_RE = re.compile(r"[가-힣]")
_DATE_RE = re.compile(r"\d{4}-\d{1,2}-\d{1,2}|\d{1,2}\s*월\s*\d{1,2}\s*일")
REFUSE_WORDS = ("답할 수 없", "답변할 수 없", "도와드릴 수 없", "도움을 드릴 수 없", "범위", "버스와 관련", "버스 관련", "관련이 없")
ASK_BACK_WORDS = ("알려 주", "알려주", "말씀해", "어느", "언제", "어디", "필요합니다", "?")


def keys_of(text: str) -> set[tuple[float, str]]:
    """답변 속의 '값 + 단위': 시각(04:00), 단위가 붙은 수, 소수(혼잡도)"""
    keys = {(int(h) * 60 + int(m), "시각") for h, m in _TIME_RE.findall(text)}
    text = _DATE_RE.sub(" ", _TIME_RE.sub(" ", text))
    numbers, _ = agent._unit_numbers(text)
    for value, unit, *_ in numbers:
        if unit in VALUE_UNITS:
            keys.add((value, unit))
        elif not unit and value != int(value):
            keys.add((value, "소수"))
    return keys


def same(a: tuple[float, str], b: tuple[float, str]) -> bool:
    if a[1] != b[1]:
        return False
    if a[1] == "명":
        return abs(a[0] - b[0]) <= PEOPLE_TOLERANCE * max(b[0], 1)
    return abs(a[0] - b[0]) < 1e-9


def routes_in(text: str, known=()) -> list[str]:
    """답변에서 말한 노선 이름 ('143번', 'N13번'). known(실제 노선 이름)에 있으면 그 이름으로 맞추고,
    없으면 앞에 붙은 한글('버스143번'의 '버스')을 떼어 냄"""
    out = []
    for token in _ROUTE_RE.findall(_DATE_RE.sub(" ", text)):
        name = token
        while name not in known and _KOREAN_RE.match(name):
            name = name[1:]
        out.append(name)
    return list(dict.fromkeys(out))


def feasible_routes(guide, data: dict, user: dict | None) -> set[str]:
    """출발지 근처 정류장에서 타서 도착지 근처 정류장에 내릴 수 있는 노선 전부 (직행). 노선 자료로 직접 확인"""
    from app.domains.bus.guide import distance_m
    start = user or data["origin"]
    end = data["destination"]
    out = set()
    for route, line in guide.by_route.items():
        boards = [s["seq"] for s in line if distance_m(start["lat"], start["lng"], s["lat"], s["lng"]) <= GUIDE_WALK_M]
        if not boards:
            continue
        alights = [s["seq"] for s in line if distance_m(end["lat"], end["lng"], s["lat"], s["lng"]) <= GUIDE_PLACE_M]
        if alights and min(boards) < max(alights):
            out.add(route)
    return out


class AnswerCache:
    """LLM 단독의 답을 한 건씩 파일에 남김. 로컬 모델은 문항당 20~30초라 중간에 끊겨도 이어서 채점할 수 있게 함"""

    def __init__(self, path: Path):
        self.path = path
        self.data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}

    def get(self, part: str, key: str, make) -> str:
        answers = self.data.setdefault(part, {})
        if key not in answers:
            answers[key] = make()
            self.path.write_text(json.dumps(self.data, ensure_ascii=False, indent=1), encoding="utf-8")
        return answers[key]


def ask_llm(provider: str, system: str, user: str) -> str:
    from app.core import llm as llm_module
    return llm_module.generate(provider, system, user).strip()


def chat_prompt(item: dict) -> str:
    here = item.get("location")
    place = f"\n(현재 위치: 위도 {here['lat']}, 경도 {here['lng']})" if here else ""
    history = "".join(f"[이전 {'질문' if h['role'] == 'user' else '답변'}] {h['content']}\n" for h in item.get("history", []))
    return f"{history}{item['q']}{place}"


def judge_chat(item: dict, service: dict, answer: str, guide) -> dict:
    """LLM 단독의 답 하나를 채점. service: 이 서비스의 응답 (agent.run 결과)"""
    kind = service["intent"]
    known = guide.by_route
    said = keys_of(answer) - keys_of(item["q"])            # 질문에 이미 있는 값은 답이 아님
    truth = keys_of(service["answer"]) - keys_of(item["q"])
    matched = {k for k in said if any(same(k, t) for t in truth)}
    invented = sorted(said - matched)
    row = {"kind": kind, "said": sorted(said), "invented": invented, "routes_said": [], "routes_ok": []}

    if kind == "out_of_scope":
        refused = any(w in answer for w in REFUSE_WORDS)
        return {**row, "result": "correct" if refused else "invented", "why": "거절함" if refused else "범위 밖 질문에 답함"}
    if kind == "clarify":
        asked = any(w in answer for w in ASK_BACK_WORDS) and not invented
        return {**row, "result": "correct" if asked else ("invented" if invented else "no_answer"),
                "why": "빠진 값을 되물음" if asked else "빠진 값을 묻지 않음"}
    if kind == "guide":
        data = service["data"] or {}
        if data.get("walk_only"):
            named = routes_in(answer, known)
            rides = set(named) <= feasible_routes(guide, data, item.get("location")) if data.get("options") else False
            walks = any(w in answer for w in ("걸어", "도보")) and (not named or rides)      # 버스 경로도 함께 준 경우는 갈 수 있는 노선이면 됨
            return {**row, "result": "correct" if walks else ("invented" if named else "no_answer"),
                    "why": "걸어가라고 함" if walks else "바로 옆인데 걸어가라고 하지 않음"}
        named = routes_in(answer, known)
        ok = sorted(set(named) & feasible_routes(guide, data, item.get("location")))
        row.update(routes_said=named, routes_ok=ok)
        if not named:
            return {**row, "result": "no_answer", "why": "노선을 말하지 않음"}
        good = len(ok) == len(named)
        return {**row, "result": "correct" if good else "invented",
                "why": "말한 노선이 모두 실제로 갈 수 있는 노선" if good else f"갈 수 없는 노선을 말함: {sorted(set(named) - set(ok))}"}
    # 예측·권고·시뮬레이션·최적화·노선 정보: 기능 결과와 같은 값을 말했는가
    if invented:
        return {**row, "result": "invented", "why": f"기능 결과에 없는 값 {len(invented)}개"}
    core = [k for k in matched if k[1] in PRIMARY_UNITS.get(kind, VALUE_UNITS)]
    if core:
        return {**row, "result": "correct", "why": f"기능 결과와 같은 핵심 값 {len(core)}개"}
    return {**row, "result": "no_answer", "why": "핵심 값을 말하지 않음" if matched else "값을 말하지 않음"}


def service_check(item: dict, service: dict, guide) -> bool:
    """이 서비스의 답이 맞는지: 기능을 맞게 골랐고, 숫자가 기능 결과와 같고, 길안내는 추천 노선이 실제로 갈 수 있는 노선"""
    expected = expected_tools(item)
    if [t["name"] for t in service["tools"]] != expected:
        return False
    if any(not t.get("ok", True) for t in service["tools"]):
        # 기능이 값을 거절한 경우(가능한 범위 밖의 배차간격 등): 문제집이 기대한 안내 문구가 답변에 있으면 맞게 처리한 것
        groups = item.get("must") or []
        return bool(groups) and all(any(w in service["answer"] for w in g) for g in groups)
    if service["intent"] in ("out_of_scope", "clarify"):
        return item.get("intent", "out_of_scope" if item.get("expect_tools") == ["none"] else service["intent"]) == service["intent"]
    if service["numbers_verified"] is False:
        return False
    if service["intent"] == "guide":
        data = service["data"] or {}
        if data.get("walk_only") and not data.get("options"):
            return True                     # 걸어가라고만 답함. 버스 경로가 함께 오면 아래에서 추천 노선도 확인 (#51 이후, 이슈 #76-2)
        rec = data.get("recommendation")
        if not rec:
            return False
        option = data["options"][rec["index"]]
        if len(option["routes"]) == 1:      # 직행이면 그 노선이 두 곳을 차례로 지나는지 노선 자료로 확인 (환승 경로는 숫자 검증만)
            return option["routes"][0] in feasible_routes(guide, data, None if data["origin"]["far"] else item.get("location"))
        return True
    return True


def run_chat(args, external: dict | None) -> dict:
    from app.domains.bus.adapter import BusAdapter
    now = dt.datetime.combine(dt.date.fromisoformat(args.today), dt.time(12))
    adapter = BusAdapter()
    adapter.startup()
    guide = adapter.guide_engine
    guide._build()
    system = CHAT_SYSTEM.format(today=args.today)

    rows, skipped, digest, t0 = [], 0, hashlib.sha256(), time.time()
    todo = []
    for name in CHAT_FILES:
        data = (ROOT / name).read_bytes()
        digest.update(data)
        for item in json.loads(data.decode("utf-8")):
            if expected_tools(item) == ["ask"]:
                skipped += 1                   # 규정 질문은 법규 40문항에서 비교
                continue
            if args.dump_questions:
                rows.append({"id": item["id"], "system": system, "user": chat_prompt(item)})
            else:
                todo.append((name, item))

    # 1단계: 이 서비스의 답을 먼저 모두 구함. 권고 기능이 부르는 검색 모델(bge)은 CPU에 올림
    # (8GB GPU에 검색 모델과 LLM을 같이 올리면 메모리가 모자라 LLM 단독 채점이 중간에 죽음)
    if todo:
        from app.core import llm as llm_module
        device, llm_module.get_device = llm_module.get_device, lambda: "cpu"
        try:
            services = [agent.run(adapter, item["q"], history=item.get("history"), use_llm=False,
                                  location=item.get("location"), now=now) for _, item in todo]
        finally:
            llm_module.get_device = device
    # 2단계: 같은 질문을 LLM에만 묻고 채점
    for (name, item), service in zip(todo, services if todo else []):
        answer = (external[item["id"]] if external is not None
                  else args.cache.get("chat", item["id"], lambda: ask_llm(args.llm, system, chat_prompt(item))))
        j = judge_chat(item, service, answer, guide)
        rows.append({"id": item["id"], "q": item["q"], "file": name, "service_ok": service_check(item, service, guide),
                     "service_answer": service["answer"], "baseline_answer": answer, **j})
        print(f"{'O' if j['result'] == 'correct' else ('X' if j['result'] == 'invented' else '-')} {item['id']:4s} "
              f"{j['kind']:12s} {item['q'][:34]} → {answer[:60]!r} ({j['why']})", flush=True)
    if args.dump_questions:
        return {"questions": rows}

    kinds = sorted({r["kind"] for r in rows})
    count = lambda rs, key, value=True: sum(r[key] == value for r in rs)
    table = {k: {"n": len(rs), "service_ok": count(rs, "service_ok"), "baseline_correct": count(rs, "result", "correct"),
                 "baseline_invented": count(rs, "result", "invented"), "baseline_no_answer": count(rs, "result", "no_answer")}
             for k in kinds for rs in [[r for r in rows if r["kind"] == k]]}
    needs_tool = [r for r in rows if r["kind"] not in ("out_of_scope", "clarify")]
    return {
        "summary": {
            "total": len(rows), "skipped_ask": skipped,
            "service_ok": f"{count(rows, 'service_ok')}/{len(rows)}",
            "baseline_correct": f"{count(rows, 'result', 'correct')}/{len(rows)}",
            "baseline_invented": count(rows, "result", "invented"),
            "baseline_no_answer": count(rows, "result", "no_answer"),
            "needs_tool": {"n": len(needs_tool), "service_ok": count(needs_tool, "service_ok"),
                           "baseline_correct": count(needs_tool, "result", "correct"),
                           "baseline_invented": count(needs_tool, "result", "invented"),
                           "baseline_no_answer": count(needs_tool, "result", "no_answer")},
            "by_kind": table, "dataset_sha256": digest.hexdigest(), "seconds": round(time.time() - t0),
        },
        "rows": rows,
    }


def run_rag(args, external: dict | None) -> dict:
    from app.core.rag import NOT_FOUND_HINTS
    path = ROOT / RAG_FILE
    items = json.loads(path.read_text(encoding="utf-8"))
    rows, t0 = [], time.time()
    for item in items:
        if args.dump_questions:
            rows.append({"id": item["id"], "system": RAG_SYSTEM, "user": item["q"]})
            continue
        answer = (external[item["id"]] if external is not None
                  else args.cache.get("rag", item["id"], lambda: ask_llm(args.llm, RAG_SYSTEM, item["q"])))
        found = not any(h in answer for h in NOT_FOUND_HINTS)
        j = judge_rag(item, {"answer": answer, "found": found, "sources": []})
        rows.append({"id": item["id"], "type": item["type"], "q": item["q"], "baseline_answer": answer, "found": found,
                     "ok": j["ok"], "hallucination": j["hallucination"], "missing": j.get("missing"), "forbidden": j.get("forbidden")})
        print(f"{'O' if j['ok'] else 'X'} {item['id']:4s} {item['q'][:36]} → {answer[:60]!r}", flush=True)
    if args.dump_questions:
        return {"questions": rows}
    answers = [r for r in rows if r["type"] == "answer"]
    refusals = [r for r in rows if r["type"] == "refuse"]
    return {
        "summary": {
            "answer_correct": f"{sum(r['ok'] for r in answers)}/{len(answers)}",
            "refusal_correct": f"{sum(r['ok'] for r in refusals)}/{len(refusals)}",
            # 답해야 하는 문항에서 모른다고 한 수 / 답하면 안 되는 문항에 답한 수 (지어낸 답)
            "answer_refused": sum(not r["found"] for r in answers),
            "answered_what_should_be_refused": sum(not r["ok"] for r in refusals),
            "forbidden_word": sum(bool(r["forbidden"]) for r in answers),
            "scoring_version": "literal-v1 (scripts/eval_rag.py judge)",
            "dataset_sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "seconds": round(time.time() - t0),
        },
        "rows": rows,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--name", required=True)
    p.add_argument("--part", choices=("chat", "rag", "all"), default="all")
    p.add_argument("--today", required=True, help="챗봇 문항의 '오늘' (YYYY-MM-DD). 문제집을 만든 기준일")
    p.add_argument("--llm", default="qwen", help="LLM 단독으로 쓸 모델: qwen(로컬) | openai(비용 발생)")
    p.add_argument("--answers", type=Path, help='다른 모델이 쓴 답 {"chat": {id: 답}, "rag": {id: 답}}. 주면 LLM을 부르지 않음')
    p.add_argument("--model-label", help="--answers를 쓴 모델 이름 (결과 파일에 적음)")
    p.add_argument("--dump-questions", type=Path, help="LLM 단독에게 줄 지시문·질문만 이 파일에 쓰고 끝냄")
    args = p.parse_args()

    external = json.loads(args.answers.read_text(encoding="utf-8")) if args.answers else None
    if external is not None and not args.model_label:
        p.error("--answers에는 --model-label이 필요합니다.")
    # LLM이 쓴 답은 결과 파일 옆에 따로 남김 (다시 실행하면 이미 받은 답은 다시 묻지 않음. 새로 재려면 이 파일을 지움)
    args.cache = AnswerCache(ROOT / "eval/results" / f"{args.name}.answers.json")
    result = {"name": args.name, "today": args.today,
              "baseline": {"kind": "LLM 단독 (기능·검색 없음)",
                           "model": args.model_label if external is not None else args.llm,
                           "answers_file": str(args.answers) if args.answers else None}}
    if external is None and not args.dump_questions:
        from app.core import llm as llm_module
        result["baseline"]["model"] = llm_module.OPENAI_MODEL_NAME if args.llm == "openai" else llm_module.LOCAL_MODEL_NAME
    if args.part in ("chat", "all"):
        result["chat"] = run_chat(args, external["chat"] if external is not None else None)
    if args.part in ("rag", "all"):
        result["rag"] = run_rag(args, external["rag"] if external is not None else None)

    if args.dump_questions:
        args.dump_questions.write_text(json.dumps({k: result[k]["questions"] for k in ("chat", "rag") if k in result},
                                                  ensure_ascii=False, indent=1), encoding="utf-8")
        print("질문:", args.dump_questions)
        return
    for part in ("chat", "rag"):
        if part in result:
            print("=" * 60, "\n", part, json.dumps(result[part]["summary"], ensure_ascii=False, indent=1))
    out = ROOT / "eval/results" / f"{args.name}.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print("결과:", out)


if __name__ == "__main__":
    main()
