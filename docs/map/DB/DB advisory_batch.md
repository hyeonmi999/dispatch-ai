---
generated: dispatch-ai-vault
kind: "DB 테이블"
table: "advisory_batch"
aliases:
  - "advisory_batch"
tags:
  - "dispatch-ai/DB"
  - "layer/저장"
  - "feature/F-04"
  - "feature/F-07"
---

# DB advisory_batch

> '전체 노선 권고' 1회 실행 = 묶음 1건 (권고 이력의 대표 항목)

- 모델: [`AdvisoryBatch`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/db/database.py#L66) in [[app.db.database]]
- 기능: [[F-04 규칙 기반 배차 권고]] · [[F-07 권고 검토·이력]]

## 컬럼

| 이름 | 타입 | 설명 |
|---|---|---|
| `id` | `Mapped[int]` |  |
| `domain` | `Mapped[str]` |  |
| `target_date` | `Mapped[datetime]` |  |
| `hour` | `Mapped[int]` |  |
| `llm` | `Mapped[str]` |  |
| `summary` | `Mapped[dict \| None]` | {"increase": 3, "keep": 2, ...} |
| `advisory_ids` | `Mapped[list \| None]` | 이 묶음에 속한 advisory_log.id |
| `created_at` | `Mapped[datetime]` |  |

## 이 테이블을 쓰는 저장소 함수

- [`save_batch`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/db/repository.py#L71)
- [`list_batches`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/db/repository.py#L88)
- [`get_batch`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/db/repository.py#L105)

## 이 테이블에 닿는 API

- `GET /api/advisories/batches` → [[app.api.routes]] [`advisory_batches`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L191)
- `GET /api/advisories/batches/{batch_id}` → [[app.api.routes]] [`advisory_batch`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L196)
- `POST /api/bus/advise/all` → [[app.domains.bus.adapter]] [`advise_all`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L546)
