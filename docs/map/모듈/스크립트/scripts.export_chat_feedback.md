---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/export_chat_feedback.py"
owners:
  - "오정훈"
features:
  - "E-6"
aliases:
  - "export_chat_feedback.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/E-6"
  - "owner/오정훈"
---

# scripts.export_chat_feedback

> [!info] 이 파일 한눈에
> **하는 일** — '아니에요'가 눌린 챗봇 질문을 다음 문제집의 후보로 뽑기 (계획서 oh-evaluation.md Task E-6)
> **어느 기능의 일부인가** — [[E-6 챗봇 답변 평가]] (오정훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [scripts/export_chat_feedback.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/export_chat_feedback.py) (70줄)
- 계층: [[배치·도구]]
- 기능: [[E-6 챗봇 답변 평가]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2eexport_5fchat_5ffeedback["export_chat_feedback"]:::me
    n_scripts_2eexport_5fchat_5ffeedback --> n_app_2edb_2edatabase["db.database"]:::db
    n_scripts_2eexport_5fchat_5ffeedback --> n_app_2edb_2erepository["db.repository"]:::db
    tests_n["테스트 1개가 import"]:::more -.-> n_scripts_2eexport_5fchat_5ffeedback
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.db.database]] · [[app.db.repository]]

## 이 파일을 import하는 테스트

[[tests.test_chat_feedback]]

## 쓰는 설정값

`LIST_LIMIT_MAX` — [[설정값 보기]]

## 주요 정의

- def [`to_candidates`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/export_chat_feedback.py#L26)
- def [`fetch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/export_chat_feedback.py#L45)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/export_chat_feedback.py#L57)
