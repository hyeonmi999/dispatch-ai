---
generated: dispatch-ai-vault
kind: "모듈"
layer: "API 계층"
source: "app/api/routes.py"
owners:
  - "오정훈"
  - "박성훈"
  - "김주혜"
features:
  - "F-00"
aliases:
  - "routes.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/API"
  - "feature/F-00"
  - "owner/오정훈"
  - "owner/박성훈"
---

# app.api.routes

> [!info] 이 파일 한눈에
> **하는 일** — 공통 API: /api/{domain}/predict·ask·advise·chat, 권고 이력·검토, 챗봇 평가
> **어느 기능의 일부인가** — [[F-00 공통 플랫폼·도메인 확장]] (초기 구현(공통))
> **어디에 있나** — [[API 계층]]: FastAPI 라우터. 로직 없이 어댑터를 부르고 이력을 저장 (공통 /api/{domain}/... + 버스 전용 /api/bus/...)
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[오정훈]], [[박성훈]], [[김주혜]]

- 원문: [app/api/routes.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py) (209줄)
- 계층: [[API 계층]]
- 기능: [[F-00 공통 플랫폼·도메인 확장]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[박성훈]], [[김주혜]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2eapi_2eroutes["api.routes"]:::me
    n_app_2emain["main"]:::api --> n_app_2eapi_2eroutes
    n_app_2eapi_2eroutes --> n_app_2ecore_2eagent["core.agent"]:::code
    n_app_2eapi_2eroutes --> n_app_2ecore_2edomain["core.domain"]:::code
    n_app_2eapi_2eroutes --> n_app_2ecore_2ellm["core.llm"]:::code
    n_app_2eapi_2eroutes --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_app_2eapi_2eroutes --> n_app_2ecore_2eschemas["core.schemas"]:::code
    n_app_2eapi_2eroutes --> n_app_2edb_2edatabase["db.database"]:::db
    n_app_2eapi_2eroutes --> n_app_2edb_2erepository["db.repository"]:::db
    tests_n["테스트 1개가 import"]:::more -.-> n_app_2eapi_2eroutes
    classDef fe fill:#e8f0fe,stroke:#4a6fa5
    classDef api fill:#fff4e0,stroke:#c08a2e
    classDef code fill:#eaf6ea,stroke:#4a8a4a
    classDef db fill:#f3e8f8,stroke:#8a4a9a
    classDef me fill:#fffbe6,stroke:#b8860b,stroke-width:2px
    classDef more fill:#f4f4f4,stroke:#999,stroke-dasharray:3 3
    classDef guard fill:#fdecea,stroke:#c0392b
    classDef human fill:#e9f7ef,stroke:#1e8449,stroke-width:2px
    classDef opt fill:#f4f4f4,stroke:#777,stroke-dasharray:4 3
```

## 여기서 정의한 API

| 메서드·경로 | 처리 함수 | 설명 | 기능 | 저장 |
|---|---|---|---|---|
| `GET /api/health` | [`health`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L52) |  | [[F-00 공통 플랫폼·도메인 확장\|F-00]] | — |
| `GET /api/domains` | [`domains`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L62) |  | [[F-00 공통 플랫폼·도메인 확장\|F-00]] | — |
| `GET /api/{domain}/schema` | [`schema`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L67) |  | [[F-00 공통 플랫폼·도메인 확장\|F-00]] | — |
| `POST /api/{domain}/predict` | [`predict`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L77) | 수요 예측 | [[F-02 승객 수 예측\|F-02]] | [[DB prediction_log\|prediction_log]] |
| `GET /api/{domain}/knowledge-status` | [`knowledge_status`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L93) | 문서 검색 색인 갱신 필요 여부 | [[F-05 법규 질의응답 (RAG)\|F-05]] | — |
| `POST /api/{domain}/ask` | [`ask`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L99) | 규정 질의응답 (근거 문서·조항 포함) | [[F-05 법규 질의응답 (RAG)\|F-05]] | [[DB qa_log\|qa_log]] |
| `POST /api/{domain}/advise` | [`advise`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L115) | 배차 권고 (needs_review) | [[F-04 규칙 기반 배차 권고\|F-04]] | [[DB advisory_log\|advisory_log]] |
| `POST /api/{domain}/chat` | [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L131) | 배차 상담 챗봇 (needs_review) | [[F-25 배차 상담 챗봇\|F-25]] | [[DB chat_log\|chat_log]] |
| `POST /api/{domain}/chat/{chat_id}/feedback` | [`chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L146) | 챗봇 답변 평가 (도움이 됐어요 / 아니에요) | [[E-6 챗봇 답변 평가\|E-6]] | [[DB chat_feedback\|chat_feedback]] [[DB chat_log\|chat_log]] |
| `GET /api/{domain}/chat/feedback` | [`chat_feedback_list`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L162) | 평가가 달린 챗봇 대화 (helpful=false면 '아니에요'만 — 다음 문제집의 후보) | [[E-6 챗봇 답변 평가\|E-6]] | [[DB chat_feedback\|chat_feedback]] [[DB chat_log\|chat_log]] |
| `GET /api/advisories` | [`advisories`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L172) |  | [[F-07 권고 검토·이력\|F-07]] | [[DB advisory_log\|advisory_log]] |
| `GET /api/advisories/batches` | [`advisory_batches`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L177) | 권고 이력 (시간대별 전체 노선 권고 묶음) | [[F-07 권고 검토·이력\|F-07]] | [[DB advisory_batch\|advisory_batch]] |
| `GET /api/advisories/batches/{batch_id}` | [`advisory_batch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L182) | 묶음 1건의 노선별 권고 | [[F-07 권고 검토·이력\|F-07]] | [[DB advisory_batch\|advisory_batch]] [[DB advisory_log\|advisory_log]] |
| `GET /api/advisories/{advisory_id}` | [`advisory_detail`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L192) |  | [[F-07 권고 검토·이력\|F-07]] | [[DB advisory_log\|advisory_log]] |
| `POST /api/advisories/{advisory_id}/review` | [`review`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L202) |  | [[F-07 권고 검토·이력\|F-07]] | [[DB advisory_log\|advisory_log]] |

## 의존

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.agent]] · [[app.core.domain]] · [[app.core.llm]] · [[app.core.registry]] · [[app.core.schemas]] · [[app.db.database]] · [[app.db.repository]]
- 이 파일을 쓰는 것: [[app.main]]

## 이 파일을 import하는 테스트

[[tests.test_bus_documents]]

## 쓰는 설정값

`LIST_LIMIT_MAX` — [[설정값 보기]]

## 주요 정의

- def [`get_domain`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L35)
- def [`validation_error`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L43)
- def [`health`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L52)
- def [`domains`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L62)
- def [`schema`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L67)
- def [`predict`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L77)
- def [`knowledge_status`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L93)
- def [`ask`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L99)
- def [`advise`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L115)
- def [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L131)
- def [`chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L146)
- def [`chat_feedback_list`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L162)
- def [`advisories`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L172)
- def [`advisory_batches`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L177)
- def [`advisory_batch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L182)
- def [`advisory_detail`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L192)
- def [`review`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L202)

## 이 파일이 나오는 곳

- 요청 흐름: [[요청 흐름 보기#배차 권고|배차 권고]]
- 요청 흐름: [[요청 흐름 보기#배차 상담 챗봇|배차 상담 챗봇]]
- 요청 흐름: [[요청 흐름 보기#규정 질의응답|규정 질의응답]]
