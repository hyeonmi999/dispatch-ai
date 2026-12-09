---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_api.py"
owners:
  - "박성훈"
  - "오정훈"
features:
  - "F-00"
  - "F-02"
  - "F-04"
  - "F-05"
  - "F-25"
  - "F-28"
  - "F-29"
  - "F-36"
aliases:
  - "test_api.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-00"
  - "feature/F-02"
  - "feature/F-04"
  - "feature/F-05"
  - "feature/F-25"
  - "feature/F-28"
  - "feature/F-29"
  - "feature/F-36"
  - "owner/박성훈"
  - "owner/오정훈"
---

# tests.test_api

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-00 공통 플랫폼·도메인 확장]] (초기 구현(공통)) · [[F-02 승객 수 예측]] (초기 구현(공통)) · [[F-04 규칙 기반 배차 권고]] (초기 구현(공통)) · [[F-05 법규 질의응답 (RAG)]] (초기 구현(공통)) · [[F-25 배차 상담 챗봇]] (오정훈) · [[F-28 버스 길안내 (챗봇)]] (오정훈) · [[F-29 노선 정보 안내 (챗봇)]] (오정훈) · [[F-36 법규 문서 관리 백오피스]] (김주혜)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[오정훈]], [[김주혜]] · 커밋으로 고친 사람 [[박성훈]], [[오정훈]]

- 원문: [tests/test_api.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py) (109줄)
- 계층: [[테스트]]
- 기능: [[F-00 공통 플랫폼·도메인 확장]] · [[F-02 승객 수 예측]] · [[F-04 규칙 기반 배차 권고]] · [[F-05 법규 질의응답 (RAG)]] · [[F-25 배차 상담 챗봇]] · [[F-28 버스 길안내 (챗봇)]] · [[F-29 노선 정보 안내 (챗봇)]] · [[F-36 법규 문서 관리 백오피스]]
- 고친 사람 (커밋 많은 순): [[박성훈]], [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fapi["tests.test_api"]:::me
    n_tests_2etest_5fapi --> n_app_2ecore_2ellm["core.llm"]:::code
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

## 부르는 API

- `GET /api/bus/documents` → [[app.domains.bus.adapter]] [`list_documents`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L311)
- `GET /api/bus/meta` → [[app.domains.bus.adapter]] [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L336)
- `GET /api/bus/routes/{route}/info` → [[app.domains.bus.adapter]] [`route_info_api`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L488)
- `GET /api/domains` → [[app.api.routes]] [`domains`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L62)
- `GET /api/{domain}/schema` → [[app.api.routes]] [`schema`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L67)
- `POST /api/bus/advise/all` → [[app.domains.bus.adapter]] [`advise_all`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L402)
- `POST /api/bus/documents` → [[app.domains.bus.adapter]] [`create_document`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L316)
- `POST /api/bus/guide` → [[app.domains.bus.adapter]] [`guide_route`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L492)
- `POST /api/{domain}/advise` → [[app.api.routes]] [`advise`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L115)
- `POST /api/{domain}/ask` → [[app.api.routes]] [`ask`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L99)
- `POST /api/{domain}/chat` → [[app.api.routes]] [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L131)
- `POST /api/{domain}/predict` → [[app.api.routes]] [`predict`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L77)

## 의존

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.llm]]

## 테스트 함수 (11개)

- `test_domains_registry`
- `test_predict`
- `test_predict_future_within_horizon`
- `test_ask_found_has_sources`
- `test_ask_not_found`
- `test_advise_fields`
- `test_not_implemented_domains`
- `test_openai_without_key_gives_clear_error`
- `test_advise_all_routes_sorted_by_urgency`
- `test_error_responses_share_status_and_detail`
- `test_error_detail_is_kept_as_before`

## 쓰는 설정값

`NOT_FOUND_ANSWER` — [[설정값 보기]]

## 주요 정의

- def [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py#L5)
- def [`test_domains_registry`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py#L9)
- def [`test_predict`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py#L14)
- def [`test_predict_future_within_horizon`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py#L23)
- def [`test_ask_found_has_sources`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py#L29)
- def [`test_ask_not_found`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py#L36)
- def [`test_advise_fields`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py#L42)
- def [`test_not_implemented_domains`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py#L54)
- def [`test_openai_without_key_gives_clear_error`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py#L61)
- def [`test_advise_all_routes_sorted_by_urgency`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py#L68)
- def [`test_error_responses_share_status_and_detail`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py#L93)
- def [`test_error_detail_is_kept_as_before`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_api.py#L104)
