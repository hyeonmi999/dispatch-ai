---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "frontend/tests/knowledgeStatus.test.mjs"
owners:
  - "김주혜"
features:
  - "F-05"
  - "F-25"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-05"
  - "feature/F-25"
  - "owner/김주혜"
---

# knowledgeStatus.test.mjs

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-05 법규 질의응답 (RAG)]] (초기 구현(공통)) · [[F-25 배차 상담 챗봇]] (오정훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[오정훈]] · 커밋으로 고친 사람 [[김주혜]]

- 원문: [frontend/tests/knowledgeStatus.test.mjs](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/frontend/tests/knowledgeStatus.test.mjs) (44줄)
- 계층: [[테스트]]
- 기능: [[F-05 법규 질의응답 (RAG)]] · [[F-25 배차 상담 챗봇]]
- 고친 사람 (커밋 많은 순): [[김주혜]]

## 부르는 API

- `GET /api/{domain}/knowledge-status` → [[app.api.routes]] [`knowledge_status`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L93)
- `POST /api/{domain}/ask` → [[app.api.routes]] [`ask`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L99)
- `POST /api/{domain}/chat` → [[app.api.routes]] [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L131)
