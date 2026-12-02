---
generated: dispatch-ai-vault
kind: "DB 테이블"
table: "chat_log"
aliases:
  - "chat_log"
tags:
  - "dispatch-ai/DB"
  - "layer/저장"
  - "feature/E-6"
  - "feature/F-24"
  - "feature/F-25"
---

# DB chat_log

> 배차 상담 챗봇 대화 1건 (F-25). 어떤 기능을 불렀는지, 숫자 검증을 통과했는지 남김

- 모델: [`ChatLog`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L95) in [[app.db.database]]
- 기능: [[E-6 챗봇 답변 평가]] · [[F-24 최적화·챗봇 이력 DB]] · [[F-25 배차 상담 챗봇]]

## 컬럼

| 이름 | 타입 | 설명 |
|---|---|---|
| `id` | `Mapped[int]` |  |
| `domain` | `Mapped[str]` |  |
| `question` | `Mapped[str]` |  |
| `answer` | `Mapped[str]` |  |
| `intent` | `Mapped[str]` |  |
| `slots` | `Mapped[dict \| None]` | {"route": "160", "date": "...", "hour": 15} |
| `tools` | `Mapped[list \| None]` | [{"name": "predict", "args": {...}, "ok": true}] |
| `sources` | `Mapped[list \| None]` |  |
| `numbers_verified` | `Mapped[bool \| None]` | 숫자를 대조하지 않는 답은 NULL |
| `llm` | `Mapped[str \| None]` |  |
| `llm_rejected` | `Mapped[bool]` | LLM 문장의 숫자가 달라 버렸으면 True |
| `elapsed_sec` | `Mapped[float \| None]` |  |
| `created_at` | `Mapped[datetime]` |  |

## 이 테이블을 쓰는 저장소 함수

- [`save_chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L151)
- [`save_chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L168)
- [`list_chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L186)

## 이 테이블에 닿는 API

- `POST /api/{domain}/chat` → [[app.api.routes]] [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L131)
- `POST /api/{domain}/chat/{chat_id}/feedback` → [[app.api.routes]] [`chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L146)
- `GET /api/{domain}/chat/feedback` → [[app.api.routes]] [`chat_feedback_list`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L162)
