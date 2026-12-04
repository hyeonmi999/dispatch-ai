---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_bus_documents.py"
owners:
  - "김주혜"
  - "오정훈"
features:
  - "F-00"
  - "F-05"
  - "F-25"
  - "F-36"
  - "F-37"
aliases:
  - "test_bus_documents.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-00"
  - "feature/F-05"
  - "feature/F-25"
  - "feature/F-36"
  - "feature/F-37"
  - "owner/김주혜"
  - "owner/오정훈"
---

# tests.test_bus_documents

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-00 공통 플랫폼·도메인 확장]] (초기 구현(공통)) · [[F-05 법규 질의응답 (RAG)]] (초기 구현(공통)) · [[F-25 배차 상담 챗봇]] (오정훈) · [[F-36 법규 문서 관리 백오피스]] (김주혜) · [[F-37 문서 열람 등급 제한]] (김주혜)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[오정훈]], [[김주혜]] · 커밋으로 고친 사람 [[김주혜]], [[오정훈]]

- 원문: [tests/test_bus_documents.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py) (482줄)
- 계층: [[테스트]]
- 기능: [[F-00 공통 플랫폼·도메인 확장]] · [[F-05 법규 질의응답 (RAG)]] · [[F-25 배차 상담 챗봇]] · [[F-36 법규 문서 관리 백오피스]] · [[F-37 문서 열람 등급 제한]]
- 고친 사람 (커밋 많은 순): [[김주혜]], [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fbus_5fdocuments["tests.test_bus_documents"]:::me
    n_tests_2etest_5fbus_5fdocuments --> n_app_2eapi_2eroutes["api.routes"]:::api
    n_tests_2etest_5fbus_5fdocuments --> n_app_2ecore_2eagent["core.agent"]:::code
    n_tests_2etest_5fbus_5fdocuments --> n_app_2ecore_2edocuments["core.documents"]:::code
    n_tests_2etest_5fbus_5fdocuments --> n_app_2ecore_2ellm["core.llm"]:::code
    n_tests_2etest_5fbus_5fdocuments --> n_app_2ecore_2erag["core.rag"]:::code
    n_tests_2etest_5fbus_5fdocuments --> n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code
    tests_n["테스트 1개가 import"]:::more -.-> n_tests_2etest_5fbus_5fdocuments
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

- `DELETE /api/bus/documents/{file}` → [[app.domains.bus.adapter]] [`delete_document`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L331)
- `GET /api/bus/documents` → [[app.domains.bus.adapter]] [`list_documents`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L311)
- `GET /api/health` → [[app.api.routes]] [`health`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L52)
- `GET /api/{domain}/knowledge-status` → [[app.api.routes]] [`knowledge_status`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L93)
- `POST /api/bus/documents` → [[app.domains.bus.adapter]] [`create_document`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L316)
- `POST /api/{domain}/ask` → [[app.api.routes]] [`ask`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L99)
- `PUT /api/bus/documents/{file}` → [[app.domains.bus.adapter]] [`update_document`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L326)

## 의존

- 이 파일이 쓰는 것: [[app.api.routes]] · [[app.config]] · [[app.core.agent]] · [[app.core.documents]] · [[app.core.llm]] · [[app.core.rag]] · [[app.domains.bus.adapter]]

## 이 파일을 import하는 테스트

[[tests.test_review_fixes]]

## 테스트 함수 (20개)

- `test_document_lifecycle_updates_cached_index`
- `test_unsafe_upload_does_not_write_files`
- `test_citizen_cannot_receive_internal_or_restricted_sources`
- `test_admin_can_receive_internal_and_restricted_sources`
- `test_citizen_finds_public_document_behind_many_restricted_ones`
- `test_markdown_files_are_not_indexed_as_documents`
- `test_grade_and_active_changes_reuse_index`
- `test_management_permissions_storage_and_basic_protection`
- `test_create_and_update_invalid_fields_use_same_status`
- `test_disabled_document_is_indexed_once_and_can_be_enabled`
- `test_legacy_manifest_is_preserved_and_local_override_wins`
- `test_index_status_tracks_content_changes_not_policy`
- `test_reupload_same_file_identity_does_not_reuse_old_content`
- `test_duplicate_files_do_not_break_search_or_status`
- `test_duplicate_diagnostics_are_deduplicated_and_admin_only`
- `test_fingerprint_reads_file_list_once`
- `test_non_public_evidence_is_not_sent_to_external_llm`
- `test_external_embedding_is_refused_before_any_request`
- `test_unknown_grade_is_not_treated_as_public`
- `test_chat_tells_why_only_evidence_came_back`

## 쓰는 설정값

`EXTERNAL_BLOCK_NOTE` · `EXTERNAL_EMBEDDING_BLOCK_MESSAGE` — [[설정값 보기]]

## 주요 정의

- def [`sample_model`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L12)
- class [`TestEmbeddings`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L17)
    - [embed_documents](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L20) · [embed_query](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L23)
- def [`document_client`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L27)
- def [`test_document_lifecycle_updates_cached_index`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L42)
- def [`test_unsafe_upload_does_not_write_files`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L74)
- def [`test_citizen_cannot_receive_internal_or_restricted_sources`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L110)
- def [`test_admin_can_receive_internal_and_restricted_sources`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L121)
- class [`GradedEmbeddings`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L139)
    - [embed_documents](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L143) · [embed_query](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L146)
- def [`test_citizen_finds_public_document_behind_many_restricted_ones`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L150)
- def [`test_markdown_files_are_not_indexed_as_documents`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L170)
- def [`test_grade_and_active_changes_reuse_index`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L182)
- def [`test_management_permissions_storage_and_basic_protection`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L203)
- def [`test_create_and_update_invalid_fields_use_same_status`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L227)
- def [`test_disabled_document_is_indexed_once_and_can_be_enabled`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L239)
- def [`test_legacy_manifest_is_preserved_and_local_override_wins`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L253)
- def [`test_index_status_tracks_content_changes_not_policy`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L270)
- def [`test_reupload_same_file_identity_does_not_reuse_old_content`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L293)
- def [`test_duplicate_files_do_not_break_search_or_status`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L316)
- def [`test_duplicate_diagnostics_are_deduplicated_and_admin_only`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L339)
- def [`test_fingerprint_reads_file_list_once`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L365)
- def [`test_non_public_evidence_is_not_sent_to_external_llm`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L383)
- def [`test_external_embedding_is_refused_before_any_request`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L407)
- def [`test_unknown_grade_is_not_treated_as_public`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L453)
- def [`test_chat_tells_why_only_evidence_came_back`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_bus_documents.py#L465)
- 그 밖에 내부 함수(`_`로 시작) 1개
