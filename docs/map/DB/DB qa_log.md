---
generated: dispatch-ai-vault
kind: "DB 테이블"
table: "qa_log"
aliases:
  - "qa_log"
tags:
  - "dispatch-ai/DB"
  - "layer/저장"
  - "feature/F-05"
  - "feature/F-07"
---

# DB qa_log

- 모델: [`QALog`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L80) in [[app.db.database]]
- 기능: [[F-05 법규 질의응답 (RAG)]] · [[F-07 권고 검토·이력]]

## 컬럼

| 이름 | 타입 | 설명 |
|---|---|---|
| `id` | `Mapped[int]` |  |
| `domain` | `Mapped[str]` |  |
| `question` | `Mapped[str]` |  |
| `answer` | `Mapped[str \| None]` |  |
| `found` | `Mapped[bool]` |  |
| `sources` | `Mapped[list \| None]` |  |
| `llm` | `Mapped[str \| None]` |  |
| `embedding` | `Mapped[str]` |  |
| `elapsed_sec` | `Mapped[float \| None]` |  |
| `created_at` | `Mapped[datetime]` |  |

## 이 테이블을 쓰는 저장소 함수

- [`save_qa`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L125)

## 이 테이블에 닿는 API

- `POST /api/{domain}/ask` → [[app.api.routes]] [`ask`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L99)
