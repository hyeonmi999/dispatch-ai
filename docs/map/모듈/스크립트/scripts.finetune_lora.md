---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/finetune_lora.py"
owners:
  - "오정훈"
  - "박성훈"
features:
  - "F-26"
aliases:
  - "finetune_lora.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-26"
  - "owner/오정훈"
  - "owner/박성훈"
---

# scripts.finetune_lora

> [!info] 이 파일 한눈에
> **하는 일** — Qwen3 LoRA 파인튜닝 — 규정 RAG 답변 (근거 인용 + 근거 없으면 '찾을 수 없음')
> **어느 기능의 일부인가** — [[F-26 법규 답변 정확도 개선]] (오정훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]], [[박성훈]]

- 원문: [scripts/finetune_lora.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/finetune_lora.py) (118줄)
- 계층: [[배치·도구]]
- 기능: [[F-26 법규 답변 정확도 개선]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2efinetune_5flora["finetune_lora"]:::me
    n_scripts_2efinetune_5flora --> n_app_2ecore_2ellm["core.llm"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.llm]]

## 쓰는 설정값

`HF_CACHE_DIR` · `HF_TOKEN` · `MODELS_DIR` · `PROCESSED_DIR` — [[설정값 보기]]

## 주요 정의

- def [`build_examples`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/finetune_lora.py#L28)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/finetune_lora.py#L41)
