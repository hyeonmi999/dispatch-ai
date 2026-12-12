---
generated: dispatch-ai-vault
kind: "계층"
tags:
  - "dispatch-ai/계층"
  - "layer/API"
---

# API 계층

> FastAPI 라우터. 로직 없이 어댑터를 부르고 이력을 저장 (공통 /api/{domain}/... + 버스 전용 /api/bus/...)

- 이 계층이 쓰는 계층: [[공통 계층]] 9 · [[저장 계층]] 3 · [[설정]] 1 · [[도메인 계층]] 1
- 이 계층을 쓰는 계층: [[테스트]] 82 · [[화면 계층]] 31 · [[배치·도구]] 10
- 숫자는 파일 사이 import(화면은 API 호출) 수입니다.

## 이 계층 안의 연결

```mermaid
flowchart LR
    n_app_2eapi_2eroutes["api.routes"]:::api
    n_app_2emain["main"]:::api
    n_app_2emain --> n_app_2eapi_2eroutes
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

## `app/api/`

| 파일 | 하는 일 | 기능 | 고친 사람 |
|---|---|---|---|
| [[app.api.routes]] | 공통 API: /api/{domain}/predict·ask·advise·chat, 권고 이력·검토, 챗봇 평가 | [[F-00 공통 플랫폼·도메인 확장\|F-00]] | 박성훈, 오정훈, 김주혜 |

## `app/`

| 파일 | 하는 일 | 기능 | 고친 사람 |
|---|---|---|---|
| [[app.main]] | FastAPI 앱 생성, 예외 처리(501·400 → {status, detail}), 도메인 레지스트리와 라우터 등록 | [[F-00 공통 플랫폼·도메인 확장\|F-00]] | 박성훈, 오정훈 |
