"""
챗봇 기능 선택의 일반화 채점 (계획서 oh-evaluation.md Task E-3)

묻는 것
1) 키워드 규칙은 **처음 보는 표현**에서도 맞는 기능을 고르는가 — 원래 문항 대 바꿔 쓴 문항
2) 같은 일을 LLM에게 시키면 어떤가 — 정확도와 문항당 시간

- 원래 문항: eval/agent_eval.json(F-33 15문항) + eval/agent_eval_extra.json(30문항)
- 바꿔 쓴 문항: eval/agent_eval.paraphrase.json (문항마다 3개. 누가 어떻게 만들었는지는 그 파일의 meta에 있음)
- 키워드 규칙: 서비스가 쓰는 app/core/agent.py 그대로 (agent.run). 기능만 맞으면 정답 (답변 문구는 보지 않음)
- LLM 분류(--router llm): 채점 스크립트 안에서만 비교. 서비스 코드는 바꾸지 않음.
  LLM에게 기능 목록과 질문을 주고 기능 이름 하나만 고르게 함 (값 뽑기·기능 실행은 하지 않음)
- 음성 문항(--negatives eval/agent_eval.negative.json, PR #53 리뷰): 넓힌 낱말이 들어 있지만 그 낱말의 기능이 정답이 아닌
  질문과 대조군. 맞힌 수와 함께 '문장에 든 낱말의 기능으로 잘못 간 수(오탐)'를 냄. 값이 빠져 되물은 경우도
  되묻기 직전에 고른 기능으로 셈 (어느 기능으로 갔는지가 오탐의 기준). 해시는 negatives_sha256으로 따로 냄

사용 (서버는 끄고 실행)
  python scripts/eval_router.py --name router_1 --today 2026-10-28                 # 키워드 규칙만 (LLM 없음)
  python scripts/eval_router.py --name router_1 --today 2026-10-28 --router llm    # LLM 분류도 함께 (로컬 모델)
  python scripts/eval_router.py --name router_1 --today 2026-10-28 --paraphrases eval/agent_eval.paraphrase2.json --negatives eval/agent_eval.negative.json
결과: eval/results/<이름>.json
"""

import argparse
import datetime as dt
import hashlib
import json
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.core import agent  # noqa: E402
from scripts.eval_agent import expected_tools  # noqa: E402

BASE_FILES = ("eval/agent_eval.json", "eval/agent_eval_extra.json")
PARAPHRASE_FILE = "eval/agent_eval.paraphrase.json"
NEGATIVE_FILE = "eval/agent_eval.negative.json"

from app.core.prompts import CHAT_ROUTER_SYSTEM_MESSAGE as ROUTER_SYSTEM  # noqa: E402
from app.core.prompts import CHAT_ROUTER_TOOLS as TOOLS  # noqa: E402


def load_items(paraphrase_file: str = PARAPHRASE_FILE) -> tuple[list[dict], str, dict]:
    """원래 문항과 바꿔 쓴 문항을 한 목록으로. 바꿔 쓴 문항은 원래 문항의 기대 기능·값·위치·이전 대화를 그대로 물려받음.
    돌려주는 값: 문항 목록, 파일 해시, 뜻이 모호하다고 표시된 문항 {id: 이유} (파일의 meta.ambiguous)"""
    digest, base = hashlib.sha256(), {}
    for name in BASE_FILES:
        data = (ROOT / name).read_bytes()
        digest.update(data)
        for item in json.loads(data.decode("utf-8")):
            base[item["id"]] = item
    data = (ROOT / paraphrase_file).read_bytes()
    digest.update(data)
    package = json.loads(data.decode("utf-8"))
    items = [{**item, "variant": "original", "base_id": item["id"]} for item in base.values()]
    for base_id, questions in package["items"].items():
        if base_id not in base:
            raise ValueError(f"바꿔 쓴 문항의 원래 문항이 없습니다: {base_id}")
        for number, question in enumerate(questions, start=1):
            items.append({**base[base_id], "id": f"{base_id}-p{number}", "q": question, "variant": "paraphrase", "base_id": base_id,
                          "no": number})
    return items, digest.hexdigest(), dict(package.get("meta", {}).get("ambiguous", {}))


def slots_ok(item: dict, response: dict) -> bool | None:
    """문항에 적어 둔 값(노선·날짜·시간·간격)을 질문에서 그대로 읽었는가. 적어 둔 값이 없는 문항은 None"""
    wanted = item.get("slots") or {}
    return all(response["slots"].get(key) == value for key, value in wanted.items()) if wanted else None


def expected_label(item: dict) -> str | None:
    """기대하는 기능 이름 하나. 범위 밖은 'none', 빠진 값을 되묻는 문항은 None(기능 선택을 채점하지 않음)"""
    tools = expected_tools(item)
    if tools:
        return tools[0]
    return None if item.get("intent") == "clarify" else "none"


def keyword_label(response: dict) -> str:
    """키워드 규칙이 고른 기능. 되묻기는 그 의도를 알 수 없으므로 'clarify'"""
    if response["tools"]:
        return response["tools"][0]["name"]
    return "none" if response["intent"] == "out_of_scope" else response["intent"]


def load_negatives(path: str = NEGATIVE_FILE) -> tuple[list[dict], str]:
    """음성 문항과 대조군. 기대 기능(expect)은 서비스 기능 이름, 범위 밖은 'none'.
    해시는 원래·바꿔 쓴 문항의 dataset_sha256과 따로 냄 (예전 결과와 해시를 그대로 비교할 수 있게)"""
    data = (ROOT / path).read_bytes()
    return json.loads(data.decode("utf-8"))["items"], hashlib.sha256(data).hexdigest()


def picked_label(response: dict, clarified_for: str | None) -> str:
    """규칙이 고른 기능. 값이 빠져 되물었으면 되묻기 직전에 고른 기능 (오탐은 '어느 기능으로 갔는가'로 봄)"""
    if response["tools"]:
        return response["tools"][0]["name"]
    if response["intent"] == "clarify":
        return clarified_for or "clarify"
    return "none" if response["intent"] == "out_of_scope" else response["intent"]


def run_picked(adapter, question: str, **kwargs) -> tuple[dict, str]:
    """agent.run을 그대로 부르고, 되물었다면 어느 기능의 값을 되물었는지도 돌려줌 (서비스 코드는 바꾸지 않음)"""
    seen = []
    original = agent._clarify

    def spy(intent, slots, routes):
        seen.append(intent)
        return original(intent, slots, routes)

    agent._clarify = spy
    try:
        response = agent.run(adapter, question, use_llm=False, **kwargs)
    finally:
        agent._clarify = original
    # 길안내는 _clarify를 거치지 않고 출발·도착을 따로 되물음
    clarified_for = (seen[-1] if seen else "guide") if response["intent"] == "clarify" else None
    return response, picked_label(response, clarified_for)


def summarize_negatives(rows: list[dict], key: str) -> dict:
    """음성 문항: 맞힌 수와 문장에 든 낱말의 기능으로 잘못 간 수(to_trigger, 오탐). 대조군: 맞힌 수"""
    out = {}
    for polarity in ("negative", "positive"):
        group = [r for r in rows if r["polarity"] == polarity]
        correct = sum(r[key] == r["expected"] for r in group)
        out[polarity] = {"n": len(group), "correct": correct, "accuracy": round(correct / len(group), 3) if group else None}
    out["negative"]["to_trigger"] = sum(r[key] == r["trigger_intent"] for r in rows if r["polarity"] == "negative")
    out["wrong"] = {r["id"]: f"{r['expected']} → {r[key]}" for r in rows if r[key] != r["expected"]}
    return out


def llm_label(text: str) -> str:
    """LLM이 쓴 글에서 기능 이름을 읽음. 목록에 없는 말이면 'invalid'"""
    words = text.strip().lower().replace("`", " ").replace(".", " ").replace(":", " ").split()
    for word in words:
        if word in TOOLS:
            return word
    return "invalid"


def summarize(rows: list[dict], key: str, ambiguous: dict | None = None) -> dict:
    out = {}
    for variant in ("original", "paraphrase"):
        group = [r for r in rows if r["variant"] == variant and r.get(key) is not None]
        correct = sum(r[key] == r["expected"] for r in group)
        out[variant] = {"n": len(group), "correct": correct, "accuracy": round(correct / len(group), 3) if group else None}
    # 원래 문항은 맞혔는데 바꿔 쓴 문항에서 틀린 것: 표현에 기대고 있었다는 뜻
    original_ok = {r["base_id"] for r in rows if r["variant"] == "original" and r.get(key) == r["expected"]}
    # 바꿔 쓴 문항의 번호별 점수: 규칙을 1번 문장만 보고 고쳤다면 2·3번이 고칠 때 보지 않은 문장
    out["by_paraphrase_no"] = {
        str(no): f"{sum(r[key] == r['expected'] for r in group)}/{len(group)}"
        for no in sorted({r["no"] for r in rows if r.get("no")})
        for group in [[r for r in rows if r.get("no") == no and r.get(key) is not None]]}
    out["lost_on_paraphrase"] = sum(r["variant"] == "paraphrase" and r["base_id"] in original_ok and r.get(key) != r["expected"]
                                    and r.get(key) is not None for r in rows)
    # 뜻이 모호하다고 표시된 문항을 뺀 점수 (위의 점수는 그대로 두고 따로 냄. 뺀 문항과 이유를 함께 적음)
    if ambiguous:
        clear = [r for r in rows if r["variant"] == "paraphrase" and r.get(key) is not None and r["id"] not in ambiguous]
        correct = sum(r[key] == r["expected"] for r in clear)
        out["paraphrase_without_ambiguous"] = {"n": len(clear), "correct": correct, "accuracy": round(correct / len(clear), 3),
                                               "excluded": ambiguous}
    # 기능도 맞고 값(노선·날짜·시간·간격)도 맞게 읽은 수. 문항에 값을 적어 둔 것만 셈
    slots_key = f"{key}_slots_ok"
    for variant in ("original", "paraphrase"):
        group = [r for r in rows if r["variant"] == variant and r.get(key) is not None and r.get(slots_key) is not None]
        if group:
            both = sum(r[key] == r["expected"] and r[slots_key] for r in group)
            out[f"{variant}_with_slots"] = {"n": len(group), "correct": both, "accuracy": round(both / len(group), 3)}
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--name", required=True)
    p.add_argument("--today", required=True, help="문항의 '오늘' (YYYY-MM-DD)")
    p.add_argument("--router", choices=("keyword", "llm", "hybrid"), default="keyword",
                   help="llm: LLM 분류도 함께 채점 / hybrid: 서비스의 llm_router=true(규칙이 모를 때만 LLM)도 함께 채점")
    p.add_argument("--llm", default="qwen")
    p.add_argument("--paraphrases", default=PARAPHRASE_FILE, help="바꿔 쓴 문항 파일")
    p.add_argument("--negatives", default=None, help=f"음성 문항 파일 (예: {NEGATIVE_FILE}). 주면 오탐 수를 따로 셈")
    args = p.parse_args()

    items, sha, ambiguous = load_items(args.paraphrases)
    now = dt.datetime.combine(dt.date.fromisoformat(args.today), dt.time(12))
    from app.domains.bus.adapter import BusAdapter
    from app.core import llm as llm_module
    adapter = BusAdapter()
    adapter.startup()

    rows = []
    # 1) 키워드 규칙: 서비스 그대로. 검색 모델은 CPU에 올림 (LLM 분류와 같이 돌릴 때 GPU가 모자라지 않게)
    device, llm_module.get_device = llm_module.get_device, lambda: "cpu"
    try:
        for item in items:
            expected = expected_label(item)
            t0 = time.perf_counter()
            response = agent.run(adapter, item["q"], history=item.get("history"), use_llm=False, location=item.get("location"), now=now)
            rows.append({"id": item["id"], "base_id": item["base_id"], "variant": item["variant"], "no": item.get("no"), "q": item["q"],
                         "expected": expected, "expected_intent": item.get("intent"),
                         "keyword": keyword_label(response) if expected is not None else None,
                         "keyword_slots_ok": slots_ok(item, response) if expected is not None else None,
                         "keyword_intent": response["intent"], "keyword_seconds": round(time.perf_counter() - t0, 3)})
    finally:
        llm_module.get_device = device
    for row in rows:      # 되묻기 문항: 기능이 아니라 '되물었는가'를 봄
        if row["expected"] is None:
            row["clarify_ok"] = row["keyword_intent"] == "clarify"

    # 2) LLM 분류
    if args.router == "llm":
        for row in rows:
            if row["expected"] is None:
                continue
            t0 = time.perf_counter()
            raw = llm_module.generate(args.llm, ROUTER_SYSTEM, row["q"], 16)
            row.update(llm=llm_label(raw), llm_raw=raw.strip()[:60], llm_seconds=round(time.perf_counter() - t0, 3))
            mark = lambda key: "O" if row[key] == row["expected"] else "X"
            print(f"{row['id']:8s} 기대 {row['expected']:10s} 규칙 {mark('keyword')} {row['keyword']:10s} LLM {mark('llm')} {row['llm']:10s} {row['q'][:36]}", flush=True)

    # 3) 규칙 + LLM: 서비스의 llm_router=true 그대로 (규칙이 모르는 질문만 LLM이 기능을 고름)
    if args.router == "hybrid":
        device, llm_module.get_device = llm_module.get_device, lambda: "cpu"
        try:
            for row, item in zip(rows, items):
                t0 = time.perf_counter()
                response = agent.run(adapter, item["q"], history=item.get("history"), use_llm=False, location=item.get("location"),
                                     now=now, llm=args.llm, llm_router=True)
                row.update(hybrid=keyword_label(response) if row["expected"] is not None else None, hybrid_intent=response["intent"],
                           hybrid_slots_ok=slots_ok(item, response) if row["expected"] is not None else None,
                           hybrid_routed_by=response["routed_by"], hybrid_seconds=round(time.perf_counter() - t0, 3))
                if row["expected"] is None:
                    row["hybrid_clarify_ok"] = response["intent"] == "clarify"
        finally:
            llm_module.get_device = device

    # 4) 음성 문항: 규칙(과 --router hybrid면 규칙 + LLM)이 어느 기능으로 보냈는지
    negative_rows = []
    if args.negatives:
        negatives, negatives_sha = load_negatives(args.negatives)
        device, llm_module.get_device = llm_module.get_device, lambda: "cpu"
        try:
            for item in negatives:
                response, picked = run_picked(adapter, item["q"], now=now)
                row = {"id": item["id"], "q": item["q"], "polarity": item["polarity"], "expected": item["expect"],
                       "trigger_word": item["trigger_word"], "trigger_intent": item["trigger_intent"],
                       "keyword": picked, "keyword_intent": response["intent"]}
                if args.router == "hybrid":
                    response, picked = run_picked(adapter, item["q"], now=now, llm=args.llm, llm_router=True)
                    row.update(hybrid=picked, hybrid_routed_by=response["routed_by"])
                negative_rows.append(row)
        finally:
            llm_module.get_device = device

    scored = [r for r in rows if r["expected"] is not None]
    clarify = [r for r in rows if r["expected"] is None]
    summary = {
        "name": args.name, "today": args.today, "paraphrases": args.paraphrases, "dataset_sha256": sha,
        "items": {"original": sum(r["variant"] == "original" for r in rows), "paraphrase": sum(r["variant"] == "paraphrase" for r in rows)},
        "keyword": {**summarize(scored, "keyword", ambiguous),
                    "median_seconds": round(statistics.median(r["keyword_seconds"] for r in scored), 3),
                    "clarify_asked_back": f"{sum(r['clarify_ok'] for r in clarify)}/{len(clarify)}"},
        # 읽는 법 (PR #52 리뷰, 김주혜): 되묻기 문항은 위 분모에 없고 clarify_asked_back으로 따로 셈.
        # 정확도는 '맞는 기능을 골랐는가'이고, 값까지 맞게 읽은 수는 *_with_slots. 답변 내용의 정확도는 이 채점이 보지 않음
        "scope": "기능 선택만 채점. 되묻기 문항은 분모에서 빼고 따로 셈. 값(노선·날짜·시간·간격)은 with_slots, 답변 내용은 eval_agent·eval_baseline",
    }
    if args.router == "llm":
        summary["llm"] = {**summarize(scored, "llm", ambiguous), "model": llm_module.OPENAI_MODEL_NAME if args.llm == "openai" else llm_module.LOCAL_MODEL_NAME,
                          "median_seconds": round(statistics.median(r["llm_seconds"] for r in scored), 3),
                          "invalid": sum(r["llm"] == "invalid" for r in scored),
                          "note": "기능 이름만 고르는 시간. 값 뽑기와 기능 실행 시간은 들어 있지 않음 (키워드 규칙의 시간에는 들어 있음)"}
    if args.router == "hybrid":
        asked = [r for r in scored if r["hybrid_routed_by"] == "llm"]
        summary["hybrid"] = {**summarize(scored, "hybrid", ambiguous), "model": llm_module.LOCAL_MODEL_NAME,
                             "median_seconds": round(statistics.median(r["hybrid_seconds"] for r in scored), 3),
                             "llm_picked": len(asked), "llm_picked_correct": sum(r["hybrid"] == r["expected"] for r in asked),
                             # 규칙만으로는 맞혔는데 LLM이 끼어들어 틀린 것 (범위 밖 질문을 기능으로 보낸 경우 등)
                             "broken_by_llm": sum(r["keyword"] == r["expected"] and r["hybrid"] != r["expected"] for r in scored),
                             "clarify_asked_back": f"{sum(r['hybrid_clarify_ok'] for r in clarify)}/{len(clarify)}"}
    if negative_rows:
        summary["negatives_file"], summary["negatives_sha256"] = args.negatives, negatives_sha
        summary["negatives"] = {"keyword": summarize_negatives(negative_rows, "keyword"),
                                "note": "되물은 문장은 되묻기 직전에 고른 기능으로 셈. to_trigger = 문장에 든 낱말의 기능으로 잘못 간 수(오탐)"}
        if args.router == "hybrid":
            summary["negatives"]["hybrid"] = summarize_negatives(negative_rows, "hybrid")
    print("=" * 60, "\n", json.dumps(summary, ensure_ascii=False, indent=1))
    out = ROOT / "eval/results" / f"{args.name}.json"
    result = {"summary": summary, "rows": rows}
    if negative_rows:
        result["negative_rows"] = negative_rows
    out.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print("결과:", out)


if __name__ == "__main__":
    main()
