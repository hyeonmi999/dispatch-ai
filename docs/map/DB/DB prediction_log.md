---
generated: dispatch-ai-vault
kind: "DB 테이블"
table: "prediction_log"
aliases:
  - "prediction_log"
tags:
  - "dispatch-ai/DB"
  - "layer/저장"
  - "feature/F-02"
  - "feature/F-07"
---

# DB prediction_log

- 모델: [`PredictionLog`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L22) in [[app.db.database]]
- 기능: [[F-02 승객 수 예측]] · [[F-07 권고 검토·이력]]

## 컬럼

| 이름 | 타입 | 설명 |
|---|---|---|
| `id` | `Mapped[int]` |  |
| `domain` | `Mapped[str]` |  |
| `target` | `Mapped[str]` | 버스: 노선번호 |
| `target_date` | `Mapped[datetime]` |  |
| `hour` | `Mapped[int \| None]` |  |
| `predicted` | `Mapped[float \| None]` |  |
| `baseline` | `Mapped[float \| None]` |  |
| `actual` | `Mapped[float \| None]` |  |
| `is_forecast` | `Mapped[bool]` |  |
| `model_version` | `Mapped[str]` |  |
| `detail` | `Mapped[dict \| None]` |  |
| `created_at` | `Mapped[datetime]` |  |

## 이 테이블을 쓰는 저장소 함수

- [`save_prediction`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L28)

## 이 테이블에 닿는 API

- `POST /api/{domain}/predict` → [[app.api.routes]] [`predict`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L77)
