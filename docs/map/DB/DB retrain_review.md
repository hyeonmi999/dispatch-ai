---
generated: dispatch-ai-vault
kind: "DB 테이블"
table: "retrain_review"
aliases:
  - "retrain_review"
tags:
  - "dispatch-ai/DB"
  - "layer/저장"
  - "feature/R-3"
---

# DB retrain_review

> 예측 오차 점검 결과(eval/results/drift/<check_id>.json)에 대한 담당자 결정 (요청 R-3).
판정 숫자는 파일에 있고, 여기에는 사람의 결정만 남김. 같은 점검을 다시 결정하면 그 줄을 고침

- 모델: [`RetrainReview`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L136) in [[app.db.database]]
- 기능: [[R-3 모델 점검·재학습 권고]]

## 컬럼

| 이름 | 타입 | 설명 |
|---|---|---|
| `id` | `Mapped[int]` |  |
| `domain` | `Mapped[str]` |  |
| `check_id` | `Mapped[str]` | forward_2026-11-02_2026-11-08 |
| `verdict` | `Mapped[str]` | 결정 당시의 판정 (retrain / ok / insufficient) |
| `status` | `Mapped[str]` | approved / held / rejected |
| `reviewer` | `Mapped[str]` |  |
| `note` | `Mapped[str \| None]` |  |
| `reviewed_at` | `Mapped[datetime]` |  |

## 이 테이블을 쓰는 저장소 함수

- [`_review_dict`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L310)
- [`get_retrain_reviews`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L315)
- [`save_retrain_review`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L325)

## 이 테이블에 닿는 API

- `GET /api/bus/drift` → [[app.domains.bus.adapter]] [`drift_checks`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L450)
- `POST /api/bus/drift/{check_id}/review` → [[app.domains.bus.adapter]] [`review_drift`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L462)
