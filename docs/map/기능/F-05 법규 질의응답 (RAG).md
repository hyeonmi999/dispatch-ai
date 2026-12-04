---
generated: dispatch-ai-vault
kind: "기능"
id: "F-05"
owner: "초기 구현(공통)"
group: "규정 지식 (RAG)"
aliases:
  - "F-05"
tags:
  - "dispatch-ai/기능"
  - "feature/F-05"
  - "group/규정_지식_RAG"
  - "layer/화면"
  - "layer/공통"
  - "layer/배치"
---

# F-05 법규 질의응답 (RAG)

> [!info] 한눈에
> **하는 일** — 법령·조례에서 근거 조항을 찾아 답변, 없으면 "찾을 수 없음"
> **입력 → 출력** — 질문 → 답변 + 출처
> **담당** 초기 구현(공통) · **묶음** [[기능별 보기|규정 지식 (RAG)]]
> **위치 (기능 목록 원문)** — `POST /api/bus/ask`, `app/core/rag.py`

## 동선 (화면 → API → 코드 → 저장)

기능 목록과 코드에서 이은 개념 동선입니다. 실제 호출 순서는 [[요청 흐름 보기]]에 있습니다.

```mermaid
flowchart LR
    n_AskPanel_2evue["AskPanel.vue"]:::fe
    n_SourceList_2evue["SourceList.vue"]:::fe
    n_POST_20_2fapi_2f_7bdomain_7d_2fask["POST /api/{domain}/ask"]:::api
    n_AskPanel_2evue --> n_POST_20_2fapi_2f_7bdomain_7d_2fask
    n_POST_20_2fapi_2f_7bdomain_7d_2fask --> n_app_2ecore_2erag
    n_POST_20_2fapi_2f_7bdomain_7d_2fask -.저장.-> n_t_5fqa_5flog[("qa_log")]:::db
    n_GET_20_2fapi_2f_7bdomain_7d_2fknowledge_2dstatus["GET /api/{domain}/knowledge-status"]:::api
    n_AskPanel_2evue --> n_GET_20_2fapi_2f_7bdomain_7d_2fknowledge_2dstatus
    n_GET_20_2fapi_2f_7bdomain_7d_2fknowledge_2dstatus --> n_app_2ecore_2erag
    n_app_2ecore_2erag["rag"]:::code
    classDef fe fill:#e8f0fe,stroke:#4a6fa5
    classDef api fill:#fff4e0,stroke:#c08a2e
    classDef code fill:#eaf6ea,stroke:#4a8a4a
    classDef db fill:#f3e8f8,stroke:#8a4a9a
```

## 코드 위치 (계층별)

- [[화면 계층]]: [[AskPanel.vue]] · [[SourceList.vue]]
- [[API 계층]]: [[app.api.routes]]
- [[공통 계층]]: [[app.core.rag]] · [[app.core.llm]] · [[app.core.prompts]]
- [[배치·도구]]: [[scripts.build_index]]
- [[저장 계층]] 테이블: [[DB qa_log|qa_log]]

## API

| 메서드·경로 | 처리 함수 | 설명 | 부르는 화면 |
|---|---|---|---|
| `POST /api/{domain}/ask` | [[app.api.routes]] [`ask`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L99) | 규정 질의응답 (근거 문서·조항 포함) | [[AskPanel.vue]] |
| `GET /api/{domain}/knowledge-status` | [[app.api.routes]] [`knowledge_status`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L93) | 문서 검색 색인 갱신 필요 여부 | [[AskPanel.vue]] [[ChatPanel.vue]] |

## 호출 그림 (코드에서 자동)

API 처리 함수에서 시작해 이름으로 하나로 정해지는 호출만 3단계까지 이었습니다. 애매한 호출은 그리지 않아 빠진 선이 있을 수 있습니다. 코드가 바뀌면 다시 만들 때 함께 바뀝니다.

### `POST /api/{domain}/ask`

```mermaid
flowchart LR
    n_app_2eapi_2eroutes_2eask["POST /api/{domain}/ask"]:::me
    n_app_2eapi_2eroutes_2eget_5fdomain["api.routes<br/>get_domain"]:::api
    n_app_2eapi_2eroutes_2eask --> n_app_2eapi_2eroutes_2eget_5fdomain
    n_app_2edb_2erepository_2esave_5fqa["db.repository<br/>save_qa"]:::db
    n_app_2eapi_2eroutes_2eask --> n_app_2edb_2erepository_2esave_5fqa
    n_app_2ecore_2eregistry_2eDomainRegistry_2eget["core.registry<br/>DomainRegistry.get"]:::code
    n_app_2eapi_2eroutes_2eget_5fdomain --> n_app_2ecore_2eregistry_2eDomainRegistry_2eget
    n_app_2ecore_2eregistry_2eDomainRegistry_2eall["core.registry<br/>DomainRegistry.all"]:::code
    n_app_2eapi_2eroutes_2eget_5fdomain --> n_app_2ecore_2eregistry_2eDomainRegistry_2eall
    n_app_2edb_2erepository_2e_5fadd["db.repository<br/>_add"]:::db
    n_app_2edb_2erepository_2esave_5fqa --> n_app_2edb_2erepository_2e_5fadd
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

### `GET /api/{domain}/knowledge-status`

```mermaid
flowchart LR
    n_app_2eapi_2eroutes_2eknowledge_5fstatus["GET /api/{domain}/knowledge-status"]:::me
    n_app_2ecore_2eregistry_2eDomainRegistry_2eget["core.registry<br/>DomainRegistry.get"]:::code
    n_app_2eapi_2eroutes_2eknowledge_5fstatus --> n_app_2ecore_2eregistry_2eDomainRegistry_2eget
    n_app_2eapi_2eroutes_2eget_5fdomain["api.routes<br/>get_domain"]:::api
    n_app_2eapi_2eroutes_2eknowledge_5fstatus --> n_app_2eapi_2eroutes_2eget_5fdomain
    n_app_2eapi_2eroutes_2eget_5fdomain --> n_app_2ecore_2eregistry_2eDomainRegistry_2eget
    n_app_2ecore_2eregistry_2eDomainRegistry_2eall["core.registry<br/>DomainRegistry.all"]:::code
    n_app_2eapi_2eroutes_2eget_5fdomain --> n_app_2ecore_2eregistry_2eDomainRegistry_2eall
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

## 확인 방법

- 테스트: [[knowledgeStatus.test.mjs]] · [[tests.test_api]] · [[tests.test_bus_documents]] · [[tests.test_rag_evaluation]] · [[tests.test_rag_search_units]] · [[tests.test_review_fixes]]
- 채점 문제집: [eval/rag_eval.json](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/eval/rag_eval.json)
- 스크립트: [[scripts.build_index]]
- 테스트 연결 규칙: 이 기능의 API를 부르거나 핵심 모듈을 import하는 테스트 + 따로 지정한 테스트

## 다른 기능과 주고받기

| 보내는 쪽 | 받는 쪽 | 무엇을 |
|---|---|---|
| [[F-05 법규 질의응답 (RAG)]] (초기 구현(공통)) | [[F-25 배차 상담 챗봇]] (오정훈) | 규정 질문은 챗봇이 RAG 경로를 그대로 부름 |
| [[F-37 문서 열람 등급 제한]] (김주혜) | [[F-05 법규 질의응답 (RAG)]] (초기 구현(공통)) | 등급 문서는 외부 LLM으로 보내지 않음 (이슈 #28, 정책 김주혜 → 구현 오정훈) |

## 이 기능이 나오는 곳

- 요청 흐름: [[요청 흐름 보기#규정 질의응답|규정 질의응답]]
- AI 신뢰 장치: [[AI 신뢰 장치 보기#근거가 없으면 '찾을 수 없음'|근거가 없으면 '찾을 수 없음']]
- AI 신뢰 장치: [[AI 신뢰 장치 보기#열람 등급과 외부 전송 차단|열람 등급과 외부 전송 차단]]
