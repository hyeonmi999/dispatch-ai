---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/conftest.py"
owners:
  - "박성훈"
features:
  - "P-9"
aliases:
  - "conftest.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/P-9"
  - "owner/박성훈"
---

# tests.conftest

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[P-9 실시간 사고·정체 알림]] (박성훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [tests/conftest.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/conftest.py) (44줄)
- 계층: [[테스트]]
- 기능: [[P-9 실시간 사고·정체 알림]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2econftest["tests.conftest"]:::me
    n_tests_2econftest --> n_app_2edomains_2ebus_2etopis["bus.topis"]:::code
    n_tests_2econftest --> n_app_2emain["main"]:::api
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

- 이 파일이 쓰는 것: [[app.domains.bus.topis]] · [[app.main]]

## 주요 정의

- def [`no_topis_http`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/conftest.py#L16)
- def [`sample_model`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/conftest.py#L27)
- def [`client`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/conftest.py#L39)
