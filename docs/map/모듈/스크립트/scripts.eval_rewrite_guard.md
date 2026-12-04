---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/eval_rewrite_guard.py"
owners:
  - "오정훈"
features:
  - "F-25"
aliases:
  - "eval_rewrite_guard.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-25"
  - "owner/오정훈"
---

# scripts.eval_rewrite_guard

> [!info] 이 파일 한눈에
> **하는 일** — LLM 다시 쓰기 검증 가드 채점 — 맞는 문장은 채택하고 틀린 문장은 거절하는지 확인
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [scripts/eval_rewrite_guard.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py) (543줄)
- 계층: [[배치·도구]]
- 기능: [[F-25 배차 상담 챗봇]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2eeval_5frewrite_5fguard["eval_rewrite_guard"]:::me
    n_scripts_2eeval_5frewrite_5fguard --> n_app_2ecore_2eagent["core.agent"]:::code
    n_scripts_2eeval_5frewrite_5fguard --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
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

- 이 파일이 쓰는 것: [[app.core.agent]] · [[app.domains.bus.advisor]]

## 주요 정의

- def [`guard`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L74)
- def [`judge`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L82)
- def [`build_predict`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L97)
- def [`build_advise`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L108)
- def [`build_guide`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L133)
- def [`build_corpus`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L143)
- def [`m_number_change`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L245)
- def [`m_number_delete`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L260)
- def [`m_number_add`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L270)
- def [`m_number_swap`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L285)
- def [`m_unit_change`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L300)
- def [`m_date_change`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L313)
- def [`m_half_day_change`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L326)
- def [`m_modifier_add`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L337)
- def [`m_label_swap`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L348)
- def [`m_negation`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L362)
- def [`m_action_flip`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L375)
- def [`m_keyword_swap`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L386)
- def [`m_level_change`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L394)
- def [`m_level_claim`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L402)
- def [`m_option_change`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L414)
- def [`m_target_change`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L424)
- def [`build_items`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L457)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rewrite_guard.py#L486)
- 그 밖에 내부 함수(`_`로 시작) 8개
