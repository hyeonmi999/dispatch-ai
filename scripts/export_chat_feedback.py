"""
'아니에요'가 눌린 챗봇 질문을 다음 문제집의 후보로 뽑기 (계획서 oh-evaluation.md Task E-6)

챗봇 답변 아래의 평가 버튼으로 쌓인 기록(chat_feedback)에서 도움이 안 됐다고 한 질문을 꺼내,
챗봇 문제집(eval/agent_eval*.json)과 같은 모양의 후보 파일로 씁니다.
**후보일 뿐입니다.** 기대하는 기능(expect_tools)은 그때 실제로 부른 기능을 그대로 적어 두므로,
사람이 읽고 "어떤 기능을 불렀어야 하는지"로 고친 뒤에 문제집에 넣습니다.

사용 (MariaDB가 켜져 있어야 함)
  python scripts/export_chat_feedback.py                       # → eval/agent_eval_candidates.json
  python scripts/export_chat_feedback.py --limit 50 --out eval/my_candidates.json
"""

import argparse
import asyncio
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.config import LIST_LIMIT_MAX  # noqa: E402


def to_candidates(rows: list[dict]) -> list[dict]:
    """평가 기록 → 문제집 후보. 같은 질문은 한 번만 (최근 것)"""
    seen, items = set(), []
    for row in rows:
        question = row["question"].strip()
        if question in seen:
            continue
        seen.add(question)
        tools = row.get("tools") or []
        items.append({
            "id": f"C{row['chat_id']}", "q": question,
            "expect_tools": tools or ["none"], "must": [], "forbid": [],
            "note": (f"사용자가 '아니에요'를 누름 ({row['updated_at']}). 그때 의도 {row['intent']}, 부른 기능 {tools or '없음'}. "
                     "expect_tools는 그때 값이므로 맞는 기능으로 고친 뒤 문제집에 넣을 것"),
            "answer_then": row["answer"],
        })
    return items


async def fetch(domain: str, limit: int) -> list[dict]:
    from app.db import database as db
    from app.db import repository as repo
    await db.init_db()
    try:
        if not db.state["available"]:
            sys.exit(f"DB에 연결할 수 없습니다: {db.state['error']}")
        return await repo.list_chat_feedback(domain, helpful=False, limit=limit)
    finally:
        await db.close_db()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--domain", default="bus")
    p.add_argument("--limit", type=int, default=LIST_LIMIT_MAX)
    p.add_argument("--out", type=Path, default=ROOT / "eval/agent_eval_candidates.json")
    args = p.parse_args()
    items = to_candidates(asyncio.run(fetch(args.domain, args.limit)))
    args.out.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"후보 {len(items)}문항 → {args.out}")


if __name__ == "__main__":
    main()
