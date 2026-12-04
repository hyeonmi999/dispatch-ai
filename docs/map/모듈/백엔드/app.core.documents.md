---
generated: dispatch-ai-vault
kind: "모듈"
layer: "공통 계층"
source: "app/core/documents.py"
owners:
  - "김주혜"
features:
  - "F-36"
  - "F-37"
aliases:
  - "documents.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/공통"
  - "feature/F-36"
  - "feature/F-37"
  - "owner/김주혜"
---

# app.core.documents

> [!info] 이 파일 한눈에
> **하는 일** — 법규 문서 파일과 등록 정보 관리.
> **어느 기능의 일부인가** — [[F-36 법규 문서 관리 백오피스]] (김주혜) · [[F-37 문서 열람 등급 제한]] (김주혜)
> **어디에 있나** — [[공통 계층]]: 도메인과 무관한 처리: 어댑터 인터페이스·레지스트리, RAG, LLM, 권고 공통, 챗봇
> **누가 만들었나** — 기능 담당 [[김주혜]] · 커밋으로 고친 사람 [[김주혜]]

- 원문: [app/core/documents.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py) (254줄)
- 계층: [[공통 계층]]
- 기능: [[F-36 법규 문서 관리 백오피스]] · [[F-37 문서 열람 등급 제한]]
- 고친 사람 (커밋 많은 순): [[김주혜]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2ecore_2edocuments["core.documents"]:::me
    n_app_2ecore_2erag["core.rag"]:::code --> n_app_2ecore_2edocuments
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2ecore_2edocuments
    tests_n["테스트 1개가 import"]:::more -.-> n_app_2ecore_2edocuments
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

## 의존

- 이 파일이 쓰는 것: [[app.config]]
- 이 파일을 쓰는 것: [[app.core.rag]] · [[app.domains.bus.adapter]]

## 이 파일을 import하는 테스트

[[tests.test_bus_documents]]

## 쓰는 설정값

`DOCS_DIR` · `DOCUMENT_LIST_LIMIT` · `MAX_DOCUMENT_BYTES` · `RAG_DOCUMENT_SUFFIXES` · `ROLE_GRADES` · `UPLOADED_DOCS_DIR` — [[설정값 보기]]

## 주요 정의

- class [`DocumentFields`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L28)
    - [trim_title](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L35)
- class [`DocumentUpdate`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L39)
- class [`DocumentInfo`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L43)
- class [`DocumentList`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L49)
- def [`read_document_manifest`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L53)
- def [`managed_document_dir`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L66)
- def [`document_records`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L73)
- def [`document_files`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L78)
- def [`require_document_admin`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L110)
- def [`write_document_manifest`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L115)
- def [`document_path`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L131)
- class [`Documents`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L154)
    - [list](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L160) · [create](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L177) · [update](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L211) · [delete](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L223) · [_existing](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/documents.py#L247)
- 그 밖에 내부 함수(`_`로 시작) 1개

## 이 파일이 나오는 곳

- 요청 흐름: [[요청 흐름 보기#법규 문서 관리와 열람 등급|법규 문서 관리와 열람 등급]]
