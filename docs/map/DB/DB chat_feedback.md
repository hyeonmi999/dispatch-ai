---
generated: dispatch-ai-vault
kind: "DB 테이블"
table: "chat_feedback"
aliases:
  - "chat_feedback"
tags:
  - "dispatch-ai/DB"
  - "layer/저장"
  - "feature/E-6"
---

# DB chat_feedback

> 챗봇 답변 1건에 대한 사용자의 평가 (도움이 됐어요 / 아니에요). chat_log는 고치지 않고 따로 둠:
새 테이블이라 기존 로컬 DB를 다시 만들 필요가 없음. 같은 답변을 다시 평가하면 그 줄을 고침.
'아니에요'가 눌린 질문은 다음 문제집의 후보로 씀 (scripts/export_chat_feedback.py)

- 모델: [`ChatFeedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L150) in [[app.db.database]]
- 기능: [[E-6 챗봇 답변 평가]]

## 컬럼

| 이름 | 타입 | 설명 |
|---|---|---|
| `id` | `Mapped[int]` |  |
| `domain` | `Mapped[str]` |  |
| `chat_id` | `Mapped[int]` | chat_log.id |
| `helpful` | `Mapped[bool]` |  |
| `updated_at` | `Mapped[datetime]` |  |

## 이 테이블을 쓰는 저장소 함수

- [`save_chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L168)
- [`list_chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L186)

## 이 테이블에 닿는 API

- `POST /api/{domain}/chat/{chat_id}/feedback` → [[app.api.routes]] [`chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L146)
- `GET /api/{domain}/chat/feedback` → [[app.api.routes]] [`chat_feedback_list`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L162)
