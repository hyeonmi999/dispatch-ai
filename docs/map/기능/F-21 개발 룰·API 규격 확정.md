---
generated: dispatch-ai-vault
kind: "기능"
id: "F-21"
owner: "오정훈"
group: "플랫폼·품질·전달"
aliases:
  - "F-21"
tags:
  - "dispatch-ai/기능"
  - "feature/F-21"
  - "group/플랫폼품질전달"
  - "owner/오정훈"
---

# F-21 개발 룰·API 규격 확정

> [!info] 한눈에
> **하는 일** — 개발 룰과 API 입출력 형식을 확정
> **입력 → 출력** — → `CONTRIBUTING.md`, `docs/contracts.md`
> **담당** [[오정훈]] · **묶음** [[기능별 보기|플랫폼·품질·전달]] · **난이도** ★☆☆☆☆
> **위치 (기능 목록 원문)** — 저장소 루트, `docs/`

## 코드 위치 (계층별)


## 확인 방법

- 테스트: [[tests.test_contracts]]
- 테스트 연결 규칙: 이 기능의 API를 부르거나 핵심 모듈을 import하는 테스트 + 따로 지정한 테스트

## 다른 기능과 주고받기

| 보내는 쪽 | 받는 쪽 | 무엇을 |
|---|---|---|
| [[F-21 개발 룰·API 규격 확정]] (오정훈) | [[F-12 배차간격 변경 시뮬레이션]] (박성훈) | API 입출력 규격(contracts.md)을 먼저 정함 |
| [[F-21 개발 룰·API 규격 확정]] (오정훈) | [[F-36 법규 문서 관리 백오피스]] (김주혜) | API 입출력 규격(contracts.md)을 먼저 정함 |

## 이 기능이 나오는 곳

- AI 신뢰 장치: [[AI 신뢰 장치 보기#오류는 한 형식으로|오류는 한 형식으로]]

## 원문 (담당자가 쓴 문서에서 그대로 옮김)

펼쳐서 읽습니다. 링크는 GitHub 원문입니다(어느 시점의 원문인지는 `00 홈`의 여는 법 4번).

> [!quote]- 담당 가이드: Step 0. 개발 룰·API 규격 확정 (F-21) · [원문](https://github.com/hyeonmi999/dispatch-ai/blob/dev/docs/guides/guide-ai-platform-oh.md)
> - 할 일: 공통 룰 파일을 PR로 올려 세 명이 확인하고, 기능끼리 주고받는 데이터 형식을 문서 하나에 정리한다.
> - 결과물: 공통 룰 PR 머지, 규격 문서 1개
> - 확인: 세 명 모두 룰 PR을 승인하고 규격 문서에 4개 항목이 채워지면 완료
>
> <details markdown="1">
> <summary>기술 세부 내용</summary>
>
> - 공통 룰 파일 6개는 [공통 룰](https://github.com/hyeonmi999/dispatch-ai/blob/dev/docs/guides/common-rules.md) 탭 참고. `.gitattributes`는 줄바꿈이 한꺼번에 바뀌므로 커밋을 따로 나눈다.
> - 규격 문서 `docs/contracts.md`
>
> | 규격 | 만드는 사람 | 쓰는 사람 |
> |---|---|---|
> | `POST /api/bus/simulate` | 박성훈 | 챗봇 |
> | `POST /api/bus/optimize` | 박성훈 | 챗봇, 발표 |
> | `POST /api/bus/chat` | 오정훈 | 채팅 화면 |
> | `eval/agent_eval.json` 형식 | 김주혜 | 챗봇 채점 |
> | `/api/bus/documents` (문서 관리 CRUD) | 김주혜 | 문서 관리 화면 |
> | `/api/bus/ask`·`/chat`의 `role` 값 (열람 등급) | 김주혜 | 챗봇, 법규 질의응답 |
>
> </details>

> [!quote]- API 규격: 기능 규격 (F-21) · [원문](https://github.com/hyeonmi999/dispatch-ai/blob/dev/docs/contracts.md)
> 기능끼리 주고받는 데이터 형식입니다. 형식을 바꾸려면 이 문서와 쓰는 쪽 코드를 **같은 PR**에서 고칩니다.
> 실제 필드 전체는 서버를 띄운 뒤 `http://127.0.0.1:8000/docs`에서 볼 수 있고, 이 문서는 다른 사람이 기대도 되는 부분만 적습니다.
>
> | 규격 | 만드는 사람 | 쓰는 사람 | 상태 |
> |---|---|---|---|
> | `POST /api/bus/simulate` | 박성훈 | 챗봇 | 구현됨 (PR #1). 챗봇 연결됨 |
> | `POST /api/bus/optimize` | 박성훈 | 챗봇, 발표 | 구현됨 (PR #1). 챗봇 연결됨. 실행 이력 저장(`run_id`, `db_saved`) 추가 |
> | `GET /api/bus/optimize/runs` | 박성훈 | 최적화 화면 | 구현됨 (park-next P-2) |
> | `GET /api/bus/backtest` | 박성훈 | 성능 비교 화면, 발표 | 구현됨 (park-next P-4) |
> | `GET /api/bus/traffic/alerts` · `/traffic/snapshots` | 박성훈 | 관제 화면 (챗봇은 아직) | 구현됨 (park-next P-9) |
> | `POST /api/bus/advise` · `/advise/all`의 `past_reviews` | 박성훈 | 권고 카드, 챗봇(아직) | 구현됨 (feat/park-presubmit, 점검표 #9). 아래 8번 |
> | `POST /api/bus/chat` | 오정훈 | 채팅 화면 | 구현됨 (예측·권고·규정·길안내·노선 정보·시뮬레이션·최적화) |
> | `POST /api/bus/guide` · `GET /api/bus/stops/search` | 오정훈 | 챗봇, 길안내 팝업 | 구현됨 |
> | `GET /api/bus/routes/{route}/info` | 오정훈 | 챗봇 | 구현됨. 출발 시각별 한 바퀴(`run_by_hour`) 추가 (PR #45 후속) |
> | `eval/agent_eval.json` 형식 | 김주혜 | 챗봇 채점 | 기본15문항 작성·실제채점. expect_tools와 기존tools 지원 |
> | `/api/bus/documents` | 김주혜 | 문서 관리 화면 | 구현됨 (PR #6). 아래 5번은 구현에 맞춰 고침 |
> | `role` 값 (열람 역할) | 김주혜 | 챗봇, 법규 질의응답 | 구현됨 (PR #6). `/ask`와 `/chat` 모두 적용 |
>
> 공통
> - 에러는 `{"status": "<코드>", "detail": "<설명>"}` 형식입니다. `status` 값: 400 `invalid_request`(LLM 설정 오류는 `llm_config_error`) · 403 `forbidden` · 404 `not_found` · 409 `conflict` · 422 `validation_error` · 500 `server_error` · 501 `not_implemented` · 503 `unavailable`. 요청 형식이 틀린 422는 `detail`이 FastAPI 기본 형식의 목록(`[{"loc", "msg", "type"}]`)이고, 그 밖에는 문장입니다 (2026-11-26, `app/main.py`에서 한꺼번에 붙임).
> - 권고·최적화·시뮬레이션·챗봇 응답에는 항상 `needs_review: true`가 있습니다.
> - 날짜는 `YYYY-MM-DD`, 시간대는 0~23 정수입니다.
>
> #### 1. `POST /api/bus/simulate` — 배차간격 변경 시뮬레이션 (F-12)
>
> ```
> 요청: {"route": "143", "date": "2026-10-28", "hour": 8, "interval": 5}
> 응답: {"route": "143", "date": "2026-10-28", "hour": 8, "daytype": "weekday", "is_forecast": true,
>        "current":   {"interval": 8.6, "trips_per_hour": 7.0, "max_congestion": 0.85, "level": "혼잡"},
>        "simulated": {"interval": 5.0, "trips_per_hour": 12.0, "max_congestion": 0.49, "level": "보통"},
>        "bounds": {"min_interval": 4, "max_interval": 12},
>        "fleet": {"buses_needed_before": 38, "buses_needed": 44, "authorized_buses": 50,
>                  "authorized_estimated": false, "over": false,
>                  "runtime": {"minutes": 242, "fixed_minutes": 230, "source": "table", "asof": "2026-10-04", "weeks": 8}},
>        "peak_segment": {"seq": 31, "from_name": "..."},
>        "segments": [{"seq": 1, "from_name": "...", "congestion_before": 0.21, "level_before": "여유",
>                      "congestion": 0.12, "level": "여유"}],
>        "assumption": "...", "needs_review": true}
> ```
>
> - `interval`이 `bounds` 밖이면 400입니다.
> - 챗봇이 쓰는 필드: `current`, `simulated`, `fleet.buses_needed_before`·`buses_needed`·`authorized_buses`·`over`, `peak_segment.from_name`.
> - **버스 대수(`buses_needed`)의 운행시간** (2026-11-28, 이슈 #42): 시간대별 운행시간 표(`data/interim/runtime_table.parquet`)가 있으면 기점 출발 시각별 한 바퀴 운행시간(그날 − 21일까지의 최근 8주 실측 중앙값)으로, 없으면 노선 기본정보의 고정 운행시간으로 셉니다. 표를 썼으면 권고(`POST /api/bus/advise`)의 `rationale`에 "N시 출발 버스의 한 바퀴 운행시간 약 M분 …" 한 줄이 붙습니다.
> - **`fleet.runtime`** (2026-12-02 추가, PR #45 리뷰): 버스 대수 계산에 쓴 그 시각 출발 버스의 한 바퀴 운행시간과 출처. 표는 커밋하지 않아 PC마다 `buses_needed`가 다를 수 있어서 응답에 남깁니다.
>   - `minutes`: 쓴 값(분), `fixed_minutes`: 노선 기본정보 고정값(분), `asof`: 쓴 표의 기준일(표를 안 썼으면 `null`)
>   - `weeks` (2026-12-03 추가, PR #45 재리뷰 LOW): 표 한 칸이 기준일까지 최근 몇 주의 중앙값인지(`BUS_RUNTIME_WEEKS`). 표를 안 썼으면 `null`. 화면 "최근 N주"가 이 값을 씀
>   - `source`: `table`(표의 실측 중앙값) · `table_filled`(표는 있으나 그 시각 칸이 비어 고정값, 실측이 3일보다 적은 칸) · `fixed`(표 없음)
>   - `table_filled`이면 권고 `rationale`도 "실측 중앙값"이 아니라 "노선 기본정보 고정값"이라고 씁니다.
> - 챗봇과 API는 같은 메서드(`BusAdapter.simulate`)를 부릅니다. 범위 밖의 간격은 챗봇에서 오류가 아니라 이유를 담은 답변으로 나옵니다.
> - 위 숫자는 형식을 보여 주는 예시입니다.
>
> #### 2. `POST /api/bus/optimize` — 전 노선 배차 최적화 (F-13)
>
> ```
> 요청: {"date": "2026-10-28", "hours": [6, 7, 8, 9],
>        "weights": {"overload": 10, "trips": 1, "change": 0}}     ← weights는 생략 가능
> 응답: {"date": "2026-10-28", "daytype": "weekday", "is_forecast": true,
>        "method": "cpsat", "status": "optimal", "solve_seconds": 0.4, "weights": {...},
>        "plan": [{"route": "143", "hour": 8, "current_trips": 7, "recommended_trips": 9, "change": 2,
>                  "action": "increase", "interval": 6.7, "buses_needed": 41, "fleet": 50,
>                  "fleet_estimated": false, "fleet_margin": 2, "max_congestion_before": 0.85, "max_congestion_after": 0.66,
>                  "upper_congestion_before": 0.93, "upper_congestion_after": 0.72,
>                  "level_after": "보통", "limited_by": null, "run_minutes": 242, "run_source": "table"}],
>        "kpi": {"overcrowded_before": 6, "overcrowded_after": 1, "extra_trips": 9, "changed": 8,
>                "increased": 6, "decreased": 2, "total_trips_before": 120, "total_trips_after": 129},
>        "binding": [], "runtime": {"asof": "2026-10-04", "routes_with_table": ["143", "150", "160", "271", "272"], "weeks": 8},
>        "skipped": [{"route": "160", "hour": 6, "reason": "..."}],
>        "assumption": "...", "cut_notice": null, "needs_review": true,
>        "run_id": 7, "db_saved": true}
> ```
>
> - `action`: `increase` · `decrease` · `keep`.
> - 승객 수 상한 비율표가 없으면 503입니다 (`python scripts/calibrate_p90.py` 먼저 실행).
> - `plan[].buses_needed`·인가대수 제약의 운행시간은 1번(시뮬레이션)의 "버스 대수의 운행시간"과 같습니다.
> - `plan[].buses_needed`의 **세는 구간**도 1번과 같습니다 (2026-12-04, 점검 9번): 그 시각 출발 버스가 도로에 있는 동안(정시 ~ 정시 + 한 바퀴) 도로 위 버스가 가장 많은 순간의 대수(`fleet.peak_on_road`). 예전엔 최적화만 "정시 ~ 다음 정시" 안에서 세어 같은 운행횟수인데 143번 7시 시뮬레이션 46대 / 최적화 39대처럼 달랐음. 한 시간대만 최적화하면 시뮬레이션과 같고, 여러 시간대를 함께 바꾸면 다른 시간대 변경까지 반영해 1~2대 다를 수 있습니다
> - `plan[].run_minutes`·`run_source`, `runtime` (2026-12-02 추가, PR #45 리뷰): 그 시각 출발 버스의 한 바퀴 운행시간(분)과 출처(1번 `fleet.runtime.source`와 같은 값), 쓴 표의 기준일과 표 값을 쓴 노선. 표가 없으면 `runtime.asof`가 `null`, `routes_with_table`이 빈 목록입니다. `runtime.weeks`(2026-12-03 추가)는 표 한 칸이 최근 몇 주의 중앙값인지, 표가 없으면 `null`.
> - 인가대수 제약은 표(3주 전까지의 중앙값)로 잰 값입니다. 그날 실제 운행시간으로 다시 재면 넘는 날이 있습니다. 여유 없이 중앙값 그대로 짜면 평가 구간(9/30~12/06) 335 노선·일 중 72일, 그중 43일은 1대 이하입니다 (`eval/results/fleet_margin_4.json`, 12/17 데이터 갱신 뒤. 12/10 갱신 뒤 9/30~11/29는 300 노선·일 중 69일 `fleet_margin_3.json`, 갱신 전 9/30~11/01은 160 노선·일 중 23일 `runtime_compare_2.json`).
> - `plan[].fleet_margin` (2026-12-04 추가): 그래서 최적화는 인가대수에서 이만큼(`BUS_OPT_FLEET_MARGIN`=2) 남기고 짭니다. 한도 = `fleet − fleet_margin`(현행이 이미 더 쓰는 순간은 현행 값). `fleet`은 진짜 인가대수 그대로. `limited_by: "인가대수 한계"`는 이 한도에 걸렸다는 뜻이라 `buses_needed`가 `fleet`보다 작아도 나올 수 있습니다. 여유를 넣은 뒤 당일 실측 기준 새 초과는 평가 구간(9/30~11/29, 300 노선·일) 69 → 23 노선·일, 그중 13일은 1대 이하 (`eval/results/fleet_margin_3.json`, 12/10 데이터 갱신 뒤. 갱신 전 160 노선·일은 37 → 15, `fleet_margin_2.json`).
> - 챗봇이 쓰는 필드: `kpi` 전체, `plan[].route·hour·current_trips·recommended_trips·change·action`, `binding`, `cut_notice`.
> - 챗봇과 API는 같은 메서드(`BusAdapter.optimize`)를 부릅니다. 챗봇은 "7시부터 9시", "출근 시간"(7~9시), "퇴근 시간"(17~19시)을 `hours`로 바꿉니다.
> - 이력 테이블 `optimization_run`에는 요청(`date`, `hours`, `weights`)과 `plan`, `kpi`, `binding`, `solve_seconds`를 저장합니다.
> - **API로 부를 때마다 이력에 한 줄 저장**하고 `run_id`(저장한 id)·`db_saved`를 돌려줍니다. DB가 꺼져 있으면 결과는 그대로이고 `run_id: null`, `db_saved: false`입니다. 챗봇이 메서드로 부른 최적화는 저장하지 않습니다.
> - 최적화 화면은 날짜·시간대를 바꿀 때마다 API를 부르므로 화면을 쓴 만큼 이력이 쌓입니다. 단 **직전 실행과 날짜·시간대·가중치·결과 요약(`status`, 과밀 전후, 운행 증감)이 모두 같으면 새 줄을 만들지 않고 직전 `run_id`를 돌려줍니다** (같은 조건을 연달아 부른 경우만. 사이에 다른 조건이 있었으면 새 줄).
>
> ##### 2-1. `GET /api/bus/optimize/runs?limit=20` — 최적화 실행 이력
>
> ```
> 응답: {"db": {"available": true, "error": null},
>        "items": [{"id": 7, "date": "2026-10-28", "hours": [6, 7, 8, 9], "weights": {"overload": 10, "trips": 1, "change": 0},
>                   "status": "optimal", "solve_seconds": 0.4, "overcrowded_before": 6, "overcrowded_after": 1,
>                   "extra_trips": 9, "created_at": "2026-11-22 03:12:45"}]}
> ```
>
> - 최근 실행부터. `limit`은 1~100(기본 20). DB가 꺼져 있으면 `items`는 빈 목록이고 `db.available: false`.
> - `hours`는 요청한 시간대입니다(운행이 없어 `plan`에서 빠진 시간대 포함).
>
> ##### 2-2. `GET /api/bus/backtest` — 배차 방식 성능 비교 (F-14)
>
> ```
> 응답: {"eval_window": {"start": "2026-09-30", "end": "2026-12-06", "days": 67},
>        "tune_window": {"start": "2026-09-01", "end": "2026-09-28", "days": 28}, "crowded_threshold": 0.8,
>        "methods": [{"name": "현행", "label": "현행", "weights": null, "reference": false, "why": null,
>                     "cells": 6498, "route_days": 335, "overcrowded_cells": 1196, "overcrowded_pct": 18.41,
>                     "total_trips": 52657.0, "trips_vs_current_pct": 0.0, "changed_cells": 0, "fleet_over_new_days": 0}, ...],
>        "pick_order": ["새로 생긴 인가대수 초과 0건", ...], "notes": ["..."], "caution": "..."}
> ```
>
> - `methods` 순서: 현행 · 규칙 · 그리디 · 최적화 · 감차 허용(`reference: true`, 참고 행). 숫자는 `eval/results/backtest.json`을 그대로 옮긴 값이고, 서버는 다시 계산하지 않습니다.
> - 결과 파일이 없으면 404(`python scripts/backtest.py`를 먼저 실행), 형식이 다르면 500.
>
> ##### 2-3. `GET /api/bus/drift` · `POST /api/bus/drift/{id}/review` — 예측 오차 점검과 재학습 권고 (요청 R-3)
>
> ```
> GET /api/bus/drift?limit=20
> 응답: {"db": {...DB 연결 상태},
>        "rules": {"mae_ratio": 1.2, "p90_coverage_min": 85.0, "min_days": 3},
>        "items": [{"id": "replay_2026-10-26_2026-11-01", "kind": "replay", "kind_label": "다시 돌려 봄",
>                   "window": {"start": "2026-10-26", "end": "2026-11-01", "days": 7},
>                   "model_version": "xgb-bus-real-202611130102", "reference_mae": 3.897,
>                   "metrics": {"rows": 77063, "stop_hour_mae": 3.913, "baseline_mae": 5.472, "model_mae_on_baseline_rows": 3.926,
>                               "route_hour_cells": 795, "p90_coverage_pct": 88.2, "mae_ratio": 1.004,
>                               "stop_hour_wape_pct": …, "baseline_wape_pct": …, "model_wape_on_baseline_rows": …,
>                               "route_hour_wape_pct": …},   // WAPE(%) = Σ|오차| ÷ Σ실제, 2026-12-04 추가. 판정 기준 아님 (옛 점검 파일엔 없음 → null)
>                   "by_daytype": {"요일유형": {...metrics와 같은 모양}}, "by_route": {"노선": {...}},
>                   "checks": [{"name": "mae_ratio", "label": "오차가 평가 때의 1.2배 이하", "value": 1.004, "limit": 1.2, "failed": false}, ...],
>                   "verdict": "ok", "recommend": false, "reasons": ["세 기준을 모두 통과했습니다. ..."],
>                   "next_steps": [], "caution": "평가 구간의 예측을 주별로 다시 채점한 값입니다. ...", "needs_review": true,
>                   "review": {"status": "approved", "reviewer": "박성훈", "note": "", "reviewed_at": "2026-11-26 15:00:00"}}]}
>
> POST /api/bus/drift/{id}/review
> 요청: {"status": "approved", "reviewer": "박성훈", "note": "11/02 주 실측으로 재학습"}
> 응답: 위 items의 한 줄 (review가 채워짐)
> ```
>
> - **누가 판정하나**: `scripts/check_drift.py`가 판정해 `eval/results/drift/<id>.json`에 남기고, 서버는 그 파일을 읽기만 합니다. `id`는 `<kind>_<첫날>_<마지막 날>`(월~일 한 주)입니다.
>   - `kind: "forward"`: 미리 만든 미래 예측(3주 앞)과 새로 받은 실측. 새 주 데이터를 받은 뒤 **다시 학습하기 전에** `python scripts/check_drift.py`
>   - `kind: "replay"`: 평가 구간(BUS_TUNE_END 다음 날 ~)의 주별 다시 채점. `python scripts/check_drift.py --replay`. 날씨·운행횟수는 실제값을 써서 실제 예측보다 오차가 조금 작습니다
> - **기준** (`app/config.py`의 `DRIFT_*`, 하나라도 걸리면 `verdict: "retrain"`, `recommend: true`): ① `metrics.mae_ratio` > 1.2 ② 작년 같은 요일보다 못함(`model_mae_on_baseline_rows` ≥ `baseline_mae`) ③ `p90_coverage_pct` < 85. 실측이 3일 미만이면 `verdict: "insufficient"`
> - **결정**: 담당자가 `approved`(승인) · `held`(보류) · `rejected`(반려)로 남기고 `retrain_review` 테이블에 기록합니다(같은 점검을 다시 결정하면 고침). 승인해도 **서버는 학습을 돌리지 않습니다**. 실행할 순서는 `next_steps`에 있습니다(권고일 때만).
> - 오류: 없는 `id` 404 · 재학습 권고가 아닌 점검(`recommend: false`, 즉 `ok`·`insufficient`)에 결정을 보내면 409(2026-12-04, 화면도 권고일 때만 버튼을 보임) · DB가 꺼져 결정을 못 남기면 503. 목록은 DB가 꺼져도 판정은 보여 주고 `review`만 `null`입니다.
> - 챗봇에서 설명할 때(오정훈): `reasons`가 판정 이유 문장, `metrics`의 숫자는 파일 그대로입니다.
>
> ##### 2-4. `GET /api/bus/traffic/alerts` · `GET /api/bus/traffic/snapshots` — 실시간 사고·정체 알림 (이슈 #42 방법 2, park-next P-9)
>
> ```
> GET /api/bus/traffic/alerts?mode=live&routes=143,150
> GET /api/bus/traffic/alerts?mode=replay&snapshot=20261128_140000
> 응답: {"source": "live", "fetched_at": "2026-11-28T14:00:00+09:00", "snapshot": "20261128_140000", "daytype": "saturday",
>        "routes": [{"route": "143",
>                    "incidents": [{"acc_id": "1112960", "type": "A01", "type_name": "교통사고", "dtype_name": "추돌사고",
>                                   "info": "…", "start": "2026-11-28T13:57:00+09:00", "expected_clear": "2026-11-28T18:00:00+09:00",
>                                   "lat": 37.5, "lng": 127.0, "distance_m": 40, "near_stop": {"seq": 31, "name": "…"}, "long_term": false,
>                                   "clear_time_unknown": false, "overdue": false}],
>                    "long_term": [...incidents와 같은 모양, 해제 예정이 7일보다 먼 것],
>                    "traffic": {"hour": 14, "links_total": 120, "links_used": 110, "coverage": 0.93,
>                                "live_minutes": 186.0, "usual_minutes": 141.0, "extra_minutes": 45.0,
>                                "usual_run": 284, "est_run": 329, "buses_usual": 46, "buses_est": 53, "authorized": 50,
>                                "fleet_short": true, "basis": "운행횟수는 그날 계획 … · 한 바퀴는 11/02 기준 시간대별 운행시간 표"},
>                    "segments": [{"seq": 14, "ratio": 0.62, "length_m": 480}],
>                    "slow_links": [{"link_id": "1000019400", "road_name": "창경궁로", "length_m": 560,
>                                    "live_kmh": 7.3, "usual_kmh": 16.5, "extra_seconds": 153}],
>                    "messages": ["143번 경로에 추돌사고, 31번째 정류장(…) 근처", "평소보다 한 바퀴 약 45분 더 걸릴 수 있음 (차량 소통 기준)",
>                                 "도로 위 버스 53대 필요 > 인가대수 50대 → 인가대수 부족 가능", "배차는 바꾸지 않았습니다. 담당자 검토 필요"]}],
>        "warnings": [], "ready": {"route_links": true, "link_speed": true, "route_segments": true, "api_key": true},
>        "criteria": {"warn_ratio": 0.15, "acc_near_m": 150, "slow_ratio": 0.67, "band_tiers": [0.85, 0.67, 0.5]},
>        "needs_review": true}
>
> GET /api/bus/traffic/snapshots?limit=50
> 응답: {"items": [{"name": "20261128_140000", "fetched_at": "2026-11-28T14:00:00+09:00", "incidents": 212, "links": 480}]}
> ```
>
> - **배차는 바꾸지 않습니다.** 알림만 하고 `needs_review: true`. 3주 앞 계획(최적화·권고)에는 들어가지 않습니다.
> - `mode=live`: TOPIS(서울 열린데이터광장)에서 받음. 5분(`TOPIS_CACHE_SECONDS`) 안에는 직전 결과를 다시 쓰고, 받을 때마다 기록(`snapshot`)을 남깁니다. `mode=replay`: 받아 둔 기록을 읽음(`snapshot`이 없으면 가장 최근). 키가 없어도 됩니다. 화면은 `source: "replay"`이면 "지금 상황 아님"을 표시합니다.
> - `incidents`: 진행 중이고 경로에서 150m(`TOPIS_ACC_NEAR_M`) 안이거나 노선 링크 위인 돌발, 가까운 순. **진행 중 = 이미 발생했고 TOPIS 목록(`AccInfo`)에 있음** (2026-12-02, PR #46 리뷰): 해제 예정 시각은 예정이라 지나도 목록에 있으면 남기고 `overdue: true`(화면 "해제 예정 지남"). TOPIS가 해제 시각을 비우면 그날 23:59:59로 두고 `clear_time_unknown: true`(예전에는 0시로 읽어 이미 끝난 것으로 처리됨). 발생 시각이 비면 그날 0시. 좌표가 숫자가 아니거나 `nan`·`inf`인 돌발은 버림.
> - `criteria` (2026-12-02): 화면이 쓰는 기준값을 `app/config.py`에서 그대로 보냄 — 경고 비율 `warn_ratio`, 경로 거리 `acc_near_m`, 많이 느린 도로 `slow_ratio`, 지도 띠 단계 `band_tiers`. 화면은 이 값으로 그리고 숫자를 따로 두지 않습니다.
> - 수집 (2026-12-02): 실시간 수집은 한 번에 하나(겹친 요청은 끝난 결과를 다시 씀). 전체 기한 30초(`TOPIS_FETCH_DEADLINE`)를 넘으면 남은 링크는 빼고 계산하고 `warnings`에 개수를 적음 (받은 비율이 70% 아래면 `extra_minutes: null`).
> - `traffic`: 노선 ↔ 링크 표·평소 링크 속도 표가 없으면 `null`(`warnings`에 이유). `extra_minutes` = 받은 링크의 (지금 − 평소) 차량 통행시간 합, 0 이상. 링크 길이의 70%(`TOPIS_MIN_COVERAGE`) 미만만 받았으면 `null`. `usual_run`은 지금 계획이 가정한 P-7 시간대별 한 바퀴(없으면 고정 운행시간). "평소보다 한 바퀴 약 N분 더" 문장은 `extra_minutes`가 `usual_run`의 15%(`TOPIS_EXTRA_WARN_RATIO`) 이상일 때만. `fleet_short`는 추가 시간을 더한 도로 위 버스 대수가 인가대수를 넘을 때 `true`.
> - `segments` (2026-11-28 추가, 지도 도로 교통 띠): 정류장 구간(`/routes/{route}/geometry`의 `segments[].seq`, 상·하행 모두)마다 `ratio` = 지금 차량 속도 ÷ 평소 같은 요일유형·시간대 속도. 그 구간에 걸친 링크 길이(× 구간 비율)로 가중하고, 지금·평소 값을 모두 받은 링크 길이가 50m(`TOPIS_SEGMENT_MIN_M`) 미만인 구간은 빠집니다. 링크 ↔ 구간 표(`route_link_segments.parquet`, `scripts/build_topis_links.sh`)가 없으면 빈 목록이고 `warnings`에 이유. 화면은 0.85·0.67·0.5 아래를 노랑·주황·빨강 띠로 그리고, 상·하행 중 더 느린 쪽을 씁니다.
> - `slow_links` (2026-11-28 추가): 지금 속도가 평소의 ⅔(`TOPIS_SLOW_RATIO`) 아래인 노선 링크, 평소보다 더 걸리는 초(`extra_seconds`)가 큰 순으로 최대 5개(`TOPIS_SLOW_LINKS_TOP`). 표가 없으면 빈 목록.
> - `ready.route_segments`: 링크 ↔ 구간 표가 있는지.
> - 오류: 키 없음·TOPIS 연결 실패·시간 초과 503(`detail`에 이유) · 없는 노선·기록 404 · 잘못된 `mode` 422.
>
> #### 3. `POST /api/bus/chat` — 배차 상담 챗봇 (F-25)
>
> ```
> 요청: {"message": "160번 10월 28일 오후 3시에 혼잡해?",
>        "history": [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}],
>        "llm": "qwen", "embedding": "bge", "use_llm": false, "role": "citizen",
>        "location": {"lat": 37.5665, "lng": 126.978}}                    ← 선택. 길안내의 출발지
> 응답: {"domain": "bus",
>        "answer": "160번 2026-10-28 15시 예상 승차는 1,509명입니다. ...",
>        "intent": "predict",
>        "slots": {"route": "160", "date": "2026-10-28", "hour": 15},
>        "tools": [{"name": "predict", "args": {"route": "160", "date": "2026-10-28", "hour": 15}, "ok": true}],
>        "sources": [{"id": 1, "document": "...", "article": "...", "page": 3, "url": null, "score": 0.61, "snippet": "..."}],
>        "numbers_verified": true, "llm": null, "llm_rejected": false, "data": null, "elapsed_sec": 0.16,
>        "needs_review": true, "chat_id": 12, "db_saved": true}
> ```
>
> | 필드 | 값 |
> |---|---|
> | `message` | 2~500자 |
> | `history` | 최대 10건, 오래된 것부터. 이어 묻기("그럼 4시는?")에 사용. 생략 가능 |
> | `use_llm` | `false`(기본)면 정해진 문장 틀로 답함. `true`면 규정 답변은 LLM이 요약함. **예측·권고 답변은 문장 틀 그대로이고, 그 아래에 LLM이 쓴 확인 사항 한 줄(`💬 …`)만 붙음** (2026-11-27, 이슈 #21. 전에는 LLM이 답변을 통째로 다시 썼음). 그 한 줄에 숫자·권고·혼잡 단계·많고 적음·전망을 말하는 낱말이 있으면 붙이지 않고 `llm_rejected: true`. 숫자가 든 문장은 LLM이 쓰지 않으므로 `numbers_verified`는 문장 틀 기준. **이 한 줄은 2026-12-04부터 기본으로 꺼짐** (`app/config.py` `CHAT_NOTE_ENABLED = False`, 이슈 #63: 통과하는 문장이 드물고 상투적이라 응답 시간만 늘어남). `use_llm: true`여도 규정 답변의 LLM 요약은 그대로 |
> | `location` | 현재 위치. 길안내 질문에서 출발 정류장을 말하지 않았을 때 출발지로 씀. 출발 정류장 이름을 말했으면, 그 이름의 정류장이 멀리 떨어진 여러 곳일 때(3-1) 사용자와 가까운 곳을 고르는 데만 씀(출발지는 말한 정류장, `data.origin.picked_by: "location"`). 응답의 `slots`·`tools`에는 좌표가 들어 있지만, 대화 기록(`chat_log`)에는 좌표를 빼고 `slots.location_used: true`만 남김 |
> | `role` | 문서 열람 역할 `citizen`(기본) · `staff` · `admin`. 규정 검색에 전달 (6번) |
> | `llm_router` (요청) | `true`면 키워드 규칙이 어느 기능인지 모르는 질문만 LLM에게 물어 기능을 고름. 기본 `false`(규칙만). LLM은 기능 이름만 고르고 값·숫자는 예전대로 (Task E-3, 2026-12-01) |
> | `routed_by` | 기능을 고른 쪽: `rule`(키워드 규칙) · `llm`(규칙이 몰라 LLM이 고름. `llm_router=true`일 때만) |
> | `intent` | `predict` · `advise` · `ask` · `guide` · `route_info` · `simulate` · `optimize` · `drift`(예측 오차 점검·재학습 권고) · `clarify`(빠진 값 되묻기) · `out_of_scope` |
> | `tools[].name` | 실제로 부른 기능: `predict`(F-02) · `advise`(F-04) · `ask`(F-05) · `guide`(F-28) · `route_info`(F-29) · `simulate`(F-12) · `optimize`(F-13) · `drift`(요청 R-3, 2-3절의 점검 결과를 읽기만 함. 가장 최근 점검에 담당자 결정(2-3절 `review`)이 있으면 답에 넣고, DB가 꺼져 있으면 결정은 말하지 않음 — 2026-12-04). 되묻기·범위 밖은 빈 목록 |
> | `slots.from_here` | `true`면 "여기서 ○○ 어떻게 가?"처럼 현재 위치에서 출발하는 질문인데 `location`이 없었다는 뜻. 화면은 위치를 얻어 같은 질문을 다시 보냄 |
> | `llm_rejected` | `true`면 LLM이 덧붙인 한 줄을 버리고 문장 틀 답변만 보냄 (금지된 낱말이 있거나, 한 줄이 아니거나, LLM이 실패함). 답변의 숫자·권고는 어느 경우에도 문장 틀 그대로 |
> | `data` | 길안내 답변일 때만 `/api/bus/guide` 응답 전체. 화면이 '지도로 보기' 팝업에 씀. 정류장 이름으로 출발한 걸어갈 거리 답변이면 `walk_only`와 함께 `options`·`recommendation`도 들어 있음 (3-1 `walk_only` 참고) |
> | `tools[].ok` | `false`면 기능이 오류를 돌려줌 (없는 노선, 예측 범위 밖 날짜). `answer`에 이유가 들어감 |
> | `numbers_verified` | 답변 속 숫자가 모두 기능 결과에 있으면 `true`. 숫자를 대조하지 않는 답(규정·되묻기·범위 밖)은 `null` |
> | `sources` | 규정 질의응답(`/ask`)의 `sources`와 같은 형식 |
>
> - 응답은 항상 200입니다. 기능 오류도 `answer`로 설명합니다. 422는 `message` 길이처럼 요청 형식이 틀렸을 때만 납니다.
> - `predict` 응답에 `congestion: {"ratio", "level"}`(그 시간대 가장 붐비는 구간)을 추가했습니다. `hour`를 준 경우에만 들어갑니다.
>
> #### 3-0. 챗봇 답변 평가 (Task E-6)
>
> ```
> POST /api/bus/chat/{chat_id}/feedback   요청: {"helpful": true}
>                                         응답: {"chat_id": 7, "helpful": true, "updated_at": "2026-12-01 21:00:00"}
> GET  /api/bus/chat/feedback?helpful=false&limit=20
>                                         응답: {"db": {...}, "items": [{"chat_id", "helpful", "updated_at", "question", "answer",
>                                                                        "intent", "tools": ["ask"], "numbers_verified"}]}
> ```
>
> - `chat_id`는 `/api/bus/chat` 응답의 `chat_id`(대화가 DB에 저장됐을 때만 있음)입니다. 화면은 `chat_id`가 있을 때만 버튼을 보입니다.
> - 같은 답변을 다시 평가하면 그 줄을 고칩니다. 없는 대화면 404, DB가 꺼져 있으면 503(남기지 못했다고 알림), `limit` 최대 100.
> - **DB**: 새 테이블 `chat_feedback`(`chat_id` 유일, `helpful`, `updated_at`). `chat_log`는 고치지 않았으므로 **로컬 DB를 다시 만들 필요가 없습니다** (서버를 다시 띄우면 테이블이 생김).
> - `python scripts/export_chat_feedback.py`: '아니에요'가 눌린 질문을 문제집과 같은 모양의 후보 파일로 뽑습니다. `expect_tools`는 그때 부른 기능이므로 사람이 고친 뒤에 문제집에 넣습니다.
>
> #### 3-1. `POST /api/bus/guide` — 버스 길안내 (F-28)
>
> ```
> 요청: {"origin": "정릉우체국앞", "destination": "종로3가역", "date": "2026-10-25", "hour": 8}
>       또는 {"lat": 37.5665, "lng": 126.978, "destination": "종로3가역", "date": "...", "hour": 8}   ← 현재 위치
> 응답: {"date": "2026-10-25", "hour": 8, "is_forecast": false,
>        "origin": {"label": "정릉우체국앞", "stop": "정릉우체국앞", "lat": 37.6, "lng": 127.0, "walk_m": 0, "far": false, "ambiguous": false,
>                   "walk_min": 0, "walk_dir": null},
>        "destination": {"stop": "종로3가역.탑골공원", "lat": 37.57, "lng": 126.99, "ambiguous": false},
>        "options": [{"kind": "direct", "routes": ["143"], "total_min": 27, "walk_min": 0, "wait_min": 4, "ride_min": 23,
>                     "max_congestion": 0.321, "level": "여유",
>                     "fastest": true, "least_crowded": true, "recommended": true,
>                     "legs": [{"route": "143", "board": {"name": "...", "seq": 6, "lat": 0, "lng": 0},
>                               "alight": {"name": "...", "seq": 17, "lat": 0, "lng": 0}, "direction": "개포동",
>                               "stops": 11, "walk_m": 0, "walk_min": 0, "board_walk_min": 0, "walk_dir": null,
>                               "exit_walk_m": 0, "exit_walk_min": 0, "exit_walk_dir": null, "interval_min": 8.6, "wait_min": 4.3,
>                               "ride_min": 23, "congestion": 0.321, "level": "여유", "start_hour": 7, "first_bus_at": null}]}],
>        "recommendation": {"index": 0, "reason": "fastest", "slower_by_min": 0},
>        "walk_only": null,
>        "assumption": "...",
>        "basis": [{"item": "걷는 거리·시간", "how": "두 지점 사이의 직선거리를 분당 70m로 나눠 올림 ...", "source": "정류장 좌표 (...)"}]}
> ```
>
> - 직행 또는 환승 한 번 경로만 찾습니다(버스만, 지하철 제외). 경로가 없으면 `options`는 빈 목록입니다.
> - **아는 노선**: `data/interim/network/`(전체 노선 정류장, `python scripts/fetch_network_stops.py`)가 있으면 서울 버스 723개 노선, 없으면 이 서비스가 예측하는 노선만.
> - **혼잡도는 예측하는 노선(143·150·160·271·272)에만 있습니다.** 그 밖의 노선은 `legs[].predicted: false`, `congestion: null`이고 배차간격은 노선 기본정보의 평일 값입니다.
> - 이름으로 찾은 정류장 주변 300m의 정류장도 타고 내릴 곳으로 봅니다(길 건너·다른 출구). 그래서 `legs[].walk_m`(타러 가는 거리)과 `legs[].exit_walk_m`(내려서 도착지까지)이 붙습니다.
> - **걷는 구간** (2026-12-01, Task E-13): 걷는 곳마다 거리·시간·방향을 따로 줍니다. 필드를 더하기만 했고 예전 필드의 뜻은 그대로입니다.
>   - `origin.walk_min`·`origin.walk_dir`: 현재 위치에서 **가장 가까운 정류장**까지 걷는 시간(분)과 방향(`"북동쪽"` 등 8방위). 정류장 이름으로 출발하면 `0`·`null`. 타는 정류장은 경로마다 다를 수 있으므로 실제로 걷는 구간은 아래 `legs[]`를 봅니다.
>   - `legs[].board_walk_min`·`walk_dir`: 그 구간을 타러 가는 걷기. 첫 구간은 출발 지점(현재 위치 또는 출발 정류장)에서, 갈아탈 때는 앞 구간에서 내린 정류장에서 시작합니다.
>   - `legs[].exit_walk_min`·`exit_walk_dir`: 내려서 도착지까지 걷기 (마지막 구간에만 값이 있음).
>   - `legs[].walk_min`은 예전과 같이 타러 가는 걷기 + 내려서 걷기의 합입니다 (`board_walk_min + exit_walk_min`).
>   - 거리는 **직선거리**, 시간은 분당 70m(`GUIDE_WALK_M_PER_MIN`)로 나눠 올린 값입니다. 보행로·횡단보도·계단은 반영하지 않습니다. 방향은 걸을 거리가 30m(`GUIDE_DIRECTION_MIN_M`) 미만이면 `null`입니다.
> - `options[].walk_min`·`wait_min`·`ride_min`: 소요 시간의 내역. **셋을 더하면 `total_min`** 입니다. `wait_min`은 반올림한 나머지라 구간별 `legs[].wait_min`의 합과 1분 안에서 다를 수 있습니다.
> - `basis`: 안내에 나오는 값(걷는 거리·시간, 기다리는 시간, 버스 타는 시간, 혼잡도, 추천 경로)마다 `{"item", "how", "source"}` — 어떻게 계산했고 어디서 온 자료인지. 화면이 답변·팝업의 경로 목록과 따로 '출처·계산 기준'으로 보여 줍니다. `assumption`(한 문단)은 그대로 둡니다.
> - `legs[].path`: 타고 가는 정류장들의 `[위도, 경도]`. 화면이 팝업 지도에 그립니다.
> - **`legs[].congestion`·`interval_min`의 시간 기준**: 구간 혼잡도·운행횟수는 버스가 기점을 떠난 시간대 기준 값입니다(`docs/decisions.md` 2026-11-13). 그래서 "N시 30분에 출발 → 걸어서 탈 정류장에 닿는 시각"에서 기점 → 그 정류장 소요 시간(공식 시간표, 없으면 운행시간 × 순번 비율)을 빼서, 그 버스가 기점을 떠난 시간대의 값을 읽습니다. 그 시간대가 `legs[].start_hour`입니다(예측하지 않는 노선은 `null`). 갈아탄 뒤 구간은 앞 구간의 걷기·대기·탑승 시간만큼 지난 시각으로 계산합니다.
> - **자정을 넘는 구간 · 첫차 대기** (2026-11-25, PR #25 리뷰 LOW 2·3): 기점을 떠난 시각이 자정을 넘으면 그 구간은 **다음 날** 값을 읽습니다(예전에는 그날 23시로 묶음). 다음 날이 예측 범위 밖이면 그 경로만 빠집니다. 첫차가 아직 그 정류장에 오지 않았고 `GUIDE_FIRST_BUS_WAIT_MAX_MIN`(60분) 안에 오면, 첫차를 기다려 타는 것으로 계산합니다: `legs[].first_bus_at`에 첫차가 그 정류장에 오는 시각(`"HH:MM"`, 기점 첫차 시각 + 첫차 시간표 소요)을 넣고 `wait_min`은 배차간격의 절반이 아니라 첫차까지 남은 분입니다. 그보다 뒤면 예전처럼 그 노선은 빠집니다. 그 밖에는 `first_bus_at: null`. 첫차 시각은 전체 노선 파일(`data/interim/network/routes.parquet`)에서 읽으므로 그 파일이 없으면 이 처리는 하지 않습니다.
> - `legs[].ride_min`(탑승 시간)은 **정류장별 공식 시간표**(첫차·막차 시각)의 구간 차이로 계산합니다. 새벽 5시까지는 첫차 시간표, 그 뒤는 막차 시간표를 쓰고, 출퇴근 시간(7~9시, 17~19시)에는 1.15를 곱합니다(가정값). 시간표가 없거나 이상한 노선은 도로 거리 ÷ 평균 속도로 계산합니다. `legs[].distance_km`은 도로 거리입니다. 실시간 교통 상황은 반영하지 않습니다.
> - **예측하지 않는 노선의 운행 여부**는 그 정류장에 첫차·막차가 닿는 시각(기점 시각 + 시간표의 기점 → 정류장 소요)으로 봅니다. 막차가 이미 지난 노선은 경로에서 빠지고, 자정을 넘겨 끝나는 노선·밤에 첫차가 뜨는 심야버스도 같은 방식입니다. 첫차·막차 시각을 모르는 노선은 거르지 않습니다. 응답 필드는 그대로입니다 (2026-11-26).
> - 정류장 이름은 일부만 적어도 됩니다 ("종로3가역" → "종로3가역.탑골공원"). 없는 이름이면 422.
> - `origin.far`가 `true`면 걸어갈 거리(500m) 안에 정류장이 없어 가장 가까운 정류장에서 타는 경로입니다. 이때 걷는 시간은 `total_min`에 넣지 않습니다 (`origin.walk_min`으로 따로 알림. 첫 구간의 `walk_m`은 0).
> - 요청한 날짜가 예측 범위 밖이면 범위 안의 가장 가까운 같은 요일로 계산하고, 응답의 `date`에 계산한 날짜를, `requested_date`에 원래 요청한 날짜를 넣습니다. 길은 날짜와 상관없이 같고 혼잡도·배차간격만 그날 기준입니다.
> - `walk_only`: 출발지(정류장 또는 현재 위치)가 도착지에서 300m 안이면 `{"walk_m": 45, "walk_min": 1}`, 그 밖에는 `null`. `walk_min`은 최소 1이고, 위치가 정류장 좌표와 같으면 `walk_m`이 0입니다(화면은 "이미 도착 정류장에 있습니다"로 표시). **⚠️ 2026-12-01에 바뀜 (이슈 #22)**: 예전에는 이때 `options`가 늘 빈 목록이었습니다. 지금은 **현재 위치에서 출발했을 때만** 빈 목록이고, **정류장 이름으로 출발했으면 버스 경로(`options`)도 함께** 줍니다. 걸을 거리가 직선거리라 다리·고가처럼 걸어서 건널 수 없는 길일 수 있어서입니다. 이때 `recommendation`과 `options[].recommended: true`도 채워지지만 화면과 챗봇은 걸어갈 수 있는 거리에서 버스를 추천하는 말은 하지 않습니다(챗봇 답변에 추천 문장이 없고, 팝업에 '추천' 표시가 없음). **API를 직접 쓰는 쪽도 `walk_only`가 있으면 이 두 값을 추천으로 쓰지 마세요** (2026-12-03, PR #51 리뷰).
> - `origin.ambiguous`·`destination.ambiguous`: 같은 이름의 정류장이 1.5km 넘게 떨어진 여러 곳에 있으면 `true`. 상대편(출발지·도착지)에서 가까운 곳부터 최대 3곳을 찾아보고, 경로가 있는 첫 번째 곳으로 안내합니다. 어디에도 경로가 없으면 가장 가까운 곳 기준으로 답합니다. **출발 정류장 이름과 함께 `lat`·`lng`를 보내면** 사용자와 가까운 곳을 먼저 봅니다 (2026-12-01, 이슈 #22). 어느 기준으로 골랐는지는 `origin.picked_by`: `location`(현재 위치) · `other_end`(상대편) · `null`(한 곳뿐). 이때도 출발지는 말한 정류장이고 좌표는 고르는 데만 씁니다.
> - `kind`: `direct` · `transfer`. `recommendation.reason`: `fastest` · `less_crowded`(조금 더 걸리지만 덜 붐빔).
> - 소요 시간은 운행시간에서 어림한 값이고, 혼잡도는 F-03의 예측값입니다.
> - `GET /api/bus/stops/search?q=종로&limit=10` → `[{"name", "lat", "lng", "routes": ["143", "271"]}]`. `limit` 최대 20.
>
> #### 3-2. `GET /api/bus/routes/{route}/info` — 노선 기본 정보 (F-29)
>
> ```
> 응답: {"route": "160", "route_type": "간선", "company": "서울교통네트웍",
>        "start": "도봉산역광역환승센터", "end": "온수동종점", "first_bus": "03:57", "last_bus": "22:10",
>        "interval_weekday": 8.0, "min_interval": 6.0, "max_interval": 13.0, "run_minutes": 261.0,
>        "run_by_hour": {"date": "2026-11-20", "asof": "2026-10-25", "daytype": "weekday", "weeks": 8,
>                        "minutes": [null, null, null, null, 248, 255, ...], "filled_hours": [22]},
>        "authorized_buses": 33.0, "authorized_estimated": true, "distance_km": 70.0,
>        "stops_count": 120, "key_stops": ["도봉산역광역환승센터", "...", "온수동종점"], "predicted": true}
> ```
>
> - 없는 노선은 404. `key_stops`는 기점에서 회차 지점까지 고르게 뽑은 정류장입니다.
> - 예측하지 않는 노선(전체 노선 파일에만 있는 노선)은 `predicted: false`이고 `min_interval`·`max_interval`·`authorized_buses`·`distance_km`·`run_by_hour`가 `null`입니다.
> - 챗봇은 "160번 버스 노선 알려줘", "143번 첫차 몇 시야?", "143번 어디서 어디까지 가?" 같은 질문에 이 기능을 부릅니다.
> - `GET /api/bus/meta`의 `routes[]`와 같은 값을 씁니다 (`adapter._route_row`). `run_minutes`는 노선 기본정보의 고정 운행시간입니다.
> - **`run_by_hour`** (2026-12-03 추가, PR #45 후속): 계획 날짜(`date`)에 쓰는 평일 기점 출발 시각(0~23시, 24칸)별 한 바퀴 운행시간(분)과 쓴 표의 기준일(`asof`). 표 한 칸은 기준일까지 최근 `weeks`주의 실측 중앙값입니다 (예시의 숫자는 형식 설명용).
>   - `date` = 오늘과 예측 범위 끝(`meta.dates.max_forecast_date`) 중 이른 날부터 거슬러 올라간 가장 가까운 평일(공휴일·`missing_dates` 제외). 예측 범위 밖의 날짜는 시뮬레이션·최적화를 돌릴 수 없어 범위 안으로 당깁니다(길안내와 같은 이유). 그래서 오늘이 범위 밖이면 `date`가 오늘보다 앞입니다.
>   - 시뮬레이션 `fleet.runtime`·최적화 `plan[].run_minutes`와 같은 함수(`BusDataset.run_profile`)·같은 규칙(기준일 ≤ 날짜 − 21일)으로 `date`의 표를 읽습니다. 그래서 **`date`로 시뮬레이션·최적화하면 그 시각 값이 같습니다.** 다른 날짜는 다른 기준일의 표를 쓸 수 있습니다.
>   - 표에 실측이 없는 시각은 `null`입니다. 출발이 있는 시각이면 시뮬레이션·최적화는 그 시각에 고정값을 쓰고 `source: table_filled`라고 밝힙니다(출발이 없는 시각은 시뮬레이션이 422).
>   - `filled_hours` (2026-12-04 추가, PR #61 리뷰 LOW 1): 그 가운데 **출발이 있는데** 실측이 없어 계획이 노선 기본값을 쓰는 시각입니다. 출발 여부는 그날 계획의 기점 출발 횟수(시뮬레이션·최적화와 같은 `departures_by_hour`)로 봅니다. 버스가 없는 시각(새벽 등)은 넣지 않습니다. 그날 계획을 읽지 못하면 `null`입니다.
>   - `date`의 '오늘': API는 실제 오늘을 씁니다. 챗봇은 대화의 '지금'(`agent.run(now=…)`, 채점 `--today`)을 넘겨, 다른 기능과 같은 날을 기준으로 고릅니다 (2026-12-04, PR #61 리뷰 LOW 2).
>   - `run_by_hour`가 `null`인 경우: `date`에 쓸 수 있는 표가 없음(표는 커밋 제외라 PC마다 다름) · 이 노선 값이 없음 · 예측 모델이 없어 계획을 돌릴 수 없음 · 14일(`ROUTE_INFO_PLAN_LOOKBACK_DAYS`)을 거슬러 올라가도 계획할 평일이 없음 · 그날 계획에 이 노선 출발이 하나도 없음(원천 집계 누락일 등. 채점 `--today`로 그런 날을 줄 때만 생김, 2026-12-04 리뷰).
>   - 챗봇은 `run_by_hour`가 있으면 "🚏 한 바퀴 약 N분 (노선 기본값)" 다음 줄에 "⏳ 평일 출발 시각별 한 바퀴: 약 A~B분, 가장 긴 때 H시 출발 (MM/DD 계획에 쓰는 값 · MM/DD 기준 최근 `weeks`주 실측 중앙값)"을 붙입니다. 없으면 예전처럼 고정값 한 줄만 씁니다.
>     - 범위와 가장 긴 시각은 실측이 있는 시각만 봅니다. 모든 실측 값이 같으면 "약 A분"만 씁니다.
>     - `filled_hours`가 있으면 괄호 끝에 ", 실측 없는 22시는 노선 기본값"처럼 그 시각을 적습니다. 빈 목록이면 붙이지 않고, `null`(모름)이면 ", 실측 없는 시각은 노선 기본값"이라고 씁니다.
>
> #### 4. `eval/agent_eval.json` — 챗봇 채점 문제집 (F-33)
>
> ```
> [{"id": "G1", "q": "160번 10월 28일 오후 3시에 혼잡해?", "tools": ["predict"],
>   "slots": {"route": "160", "date": "2026-10-28", "hour": 15}},
>  {"id": "G2", "q": "버스 늘리려면 뭐 해야 돼?", "tools": ["ask"]},
>  {"id": "G3", "q": "271번 몇 명 타?", "tools": [], "intent": "clarify"},
>  {"id": "G4", "q": "오늘 점심 메뉴 추천해줘", "tools": [], "intent": "out_of_scope"}]
> ```
>
> - `tools`: 불러야 하는 기능 이름 목록(위 3번의 `tools[].name`과 같은 값). 아무것도 부르면 안 되는 문항은 빈 목록.
> - 이어 묻기 문항은 `history`(이전 대화)를, 현재 위치를 쓰는 길안내 문항은 `location`을 함께 적습니다.
> - 형식 예시와 채점 방법은 `eval/agent_eval.sample.json`(기존 연습용 예시)과 `scripts/eval_agent.py`를 보면 됩니다. 채점: `python scripts/eval_agent.py --name agent_1`
> - `slots`·`intent`는 선택. 적으면 그 값도 채점합니다. 기본15문항에는 계산질문의 노선·날짜·시간/시간대·간격과 G9 노선번호의 정답값을 지정합니다.
> - 날짜는 "내일" 같은 말 대신 `10월 28일`처럼 적습니다 (채점하는 날에 따라 답이 달라지지 않게).
> - 채점: 응답의 `tools[].name` 목록이 `tools`와 같으면 정답. 합격 기준 90%.
> - Step5 기본세트는15문항(5개 기능별2문항·범위밖5문항)입니다. tools의 순서와 intent·slots를 모두 지정한 문항은 해당 값까지 일치해야 합니다.
> - expect_tools도 지원합니다. ["none"]은 실제 호출[]와 intent=out_of_scope를 요구하며 clarify는 오답입니다. 기존 tools:[]는 기존처럼 intent를 따로 적어 되묻기·범위밖을 구분합니다.
> - 두 도구 필드를 동시에 적으면 정규화한 목록이 일치해야 합니다. 알 수 없는 도구·혼합 none·필드 누락·중복id는 실행 전에 거부합니다.
> - must는 그룹마다 한 단어 이상, forbid는 금지어 부재를 검사합니다. 빈 목록은 검사하지 않으며 note는 메모입니다. 현재 기본15문항은 키워드 조건을 비워두고 기능 선택만 검사합니다.
> - --check-only는 모델을 실행하지 않고 형식을 검사합니다. 결과의 scoring_version=agent-eval-v2와 dataset_sha256으로 기준·문항을 식별합니다.
> - tool_execution_errors는 선택한 기능의 실제 실행 오류 수이며 기능 선택 점수와 별개입니다.
> - 기능 호출 자체가 오류를 반환해도 올바른 기능을 선택했다면 현재 채점기는 정답으로 셉니다. 결과의 got_tools[].ok도 별도로 확인해야 합니다.
> - 실제 챗봇/예측/규정 코드를 문제집에 맞춰 고치지 않습니다. 오답은 담당자 검토 자료로 남깁니다.
>
> #### 4-1. `eval/rag_eval.json` `gold_articles` · 검색 전용 결과 (E-4)
>
> - 정답형(`type=="answer"`) 항목에만 `gold_articles: [{"document": str, "article": str|null}]`. 키는 항목당 한 번. 거절형은 없음.
> - 일치: 공백 정규화 후 `document`는 부분 문자열, `article`은 접두 일치(`null`이면 문서만). 여러 개면 하나만 맞아도 hit. 형식: PDF `"제N조(제목) ① 제2호 마목"`, 보도자료 `"본문 N"`.
> - `python scripts/eval_rag.py --retrieval-only [--k 4] [--name rag_retrieval_1]` → `eval/results/<name>.json` = `{"summary","rows"}`. LLM을 로드하지 않음. 검색은 `max(k,3)`개라 hit@3은 k<3이어도 상위 3개 기준.
> - `summary`: `name, mode("retrieval_only"), embedding, role, k, n, hit_at_1/3/k(소수 4자리), hit_at_1/3/k_n("a/b"), mrr, seconds`
> - `rows[]`: `id, q, gold_articles, rank(상위 k 안 첫 일치, 없으면 null), hit_at_1/3/k(bool), retrieved(["문서 조항"]), scores(retrieved와 같은 길이)`
> - 읽는 쪽은 `summary.mode`로 분기. `mode`가 없으면 기존 judge 결과(`answer_correct` 등). 두 키 집합은 섞지 않음. 오류는 결과 파일 없이 `p.error`(종료 코드 2).
>
> #### 5. `/api/bus/documents` — 법규 문서 관리 (F-36)
>
> 로컬 시연용 `role` 쿼리를 받으며 기본값은 `citizen`입니다. 로그인 인증은 별도 범위입니다.
>
> | 메서드 | 경로 | 설명 |
> |---|---|---|
> | GET | `/api/bus/documents?role=citizen&limit=100` | 역할이 볼 수 있는 등급의 목록 `{"items": [...]}`. limit 1~1000 |
> | POST | `/api/bus/documents?role=admin` | multipart file·title·type·grade. 201 |
> | PUT | `/api/bus/documents/{file}?role=admin` | JSON title·type·grade·active. 200 |
> | DELETE | `/api/bus/documents/{file}?role=admin` | 업로드 파일과 목록 항목 삭제. 204 |
>
> - 추가·수정·삭제는 admin만 허용하며 나머지 역할은 403입니다. 목록은 공개·내부·제한 등급을 역할별로 거릅니다.
> - 문서 응답은 file·title·type·grade·active·created_at·deletable입니다. 기존 기본 문서의 created_at은 null일 수 있습니다.
> - 기본 PDF·TXT는 docs/bus/에서 팀이 공유하고, 화면 업로드는 Git에서 제외한 data/docs/bus/에 저장합니다.
> - 운영 목록은 data/docs/bus/documents.json이며 커밋하지 않습니다. 기존 docs/bus/documents.json도 읽되 로컬 운영 목록이 우선합니다. 공개 기본 메타정보는 docs/bus/document_defaults.json으로 공유하며, 우선순위는 기본값 < 기존 목록 < 로컬 운영 목록입니다. 기본값 파일에 운영 중 설정이나 비공개 문서 정보를 저장하지 않습니다.
> - 기본 문서는 deletable=false이며 삭제는 403입니다. 제목·등급·사용 여부 변경은 운영 목록에만 저장합니다.
> - 업로드·목록 관리에서는 기본·업로드 폴더 전체에서 대소문자를 무시한 같은 파일명을 충돌로 처리합니다(409). 없는 파일은 404입니다. 수동으로 중복 파일이 생기면 검색·상태 확인은 중복된 양쪽 파일을 제외하고 나머지 문서로 동작합니다. 관리 목록의 409를 확인한 뒤 중복을 해소해야 합니다.
> - PDF·UTF-8 TXT만 최대 20MB까지 허용합니다. 경로·확장자·내용·크기 오류는 400, 제목·종류·등급 검증은 추가·수정 모두 422입니다.
> - 종류는 법령·조례·보도자료·내부자료, 등급은 공개·내부·제한입니다.
> - 사용 중지 문서도 색인에는 유지하고, 검색 시 최신 등급·사용 여부를 적용합니다. 정책만 바뀌면 재색인하지 않습니다.
> - 파일 추가·삭제·내용 수정이나 제목 변경은 다음 검색에서 재색인합니다. 갱신 판단에는 파일 수정 시각(ns)과 등록 시각(created_at)도 포함해 같은 이름·크기·제목의 재업로드를 구분합니다. Markdown 출처 목록은 검색에서 제외합니다.
> - GET /api/bus/knowledge-status?embedding=bge 는 rebuild_required(bool)만 반환합니다. 파일명이나 문서 내용을 노출하지 않습니다. 질문 화면과 챗봇은 이 상태로 검색 색인 갱신 대기를 안내합니다. 안내용 상태 조회는 실패하거나 3초 안에 응답하지 않아도 실제 질문 전송을 계속합니다.
> - 기존 업로드는 자동 이동하지 않습니다. 관리자가 기존 docs/bus 자료를 확인한 뒤 새 업로드 경로로 이관해야 합니다.
>
> #### 6. `role` 값 — 문서 열람 역할 (F-37)
>
> | `role` (요청) | 화면 표시 | 검색에 쓰는 문서 등급 |
> |---|---|---|
> | `citizen` (기본) | 시민 | `공개` |
> | `staff` | 배차 담당자 | `공개`, `내부` |
> | `admin` | 관리자 | `공개`, `내부`, `제한` |
>
> - `/api/bus/ask`와 `/api/bus/chat` 요청에 `role`을 넣습니다. 생략하면 `citizen`, 모르는 값이면 422.
> - **외부 전송 차단 (이슈 #28, 2026-11-25)** — 응답 필드는 그대로이고 값만 달라집니다.
>   - 근거에 공개가 아닌 문서가 있고 `llm="openai"` · `use_llm=true`이면 OpenAI를 부르지 않습니다. `/ask` 응답은 `found: true`, `answer: null`, `llm: null`, `sources`는 그대로, `note`에 이유가 들어갑니다(`use_llm=false`일 때와 같은 모양에 `note`만 추가). `/chat`은 근거 목록 답변 끝에 같은 이유를 한 줄 붙입니다.
>   - 공개가 아닌 문서가 하나라도 등록돼 있으면 `embedding="openai"` 요청은 400입니다 (`{"status", "detail"}`, 문서 이름은 넣지 않음). `embedding="bge"`를 쓰면 됩니다.
> - 볼 수 없는 등급의 문서는 검색 단계에서 빠지고, 남은 근거가 없으면 "찾을 수 없음"으로 답합니다.
> - 볼 수 없는 문서가 앞 순위를 차지해도, 허용된 문서가 `k`개 찰 때까지 후보를 늘려 찾습니다(#8에서 고침).
> - 배차 권고(`/advise`)에 붙는 근거 조항은 항상 `citizen` 기준(공개 문서)입니다.
> - 로그인이 없는 시연용 기능입니다. `role`은 화면에서 고르는 값입니다.
>
>
> #### 7. 법규 문제집과 채점 방식 (F-32)
>
> - eval/rag_eval.json은 기존 20문항을 순서·내용 그대로 유지하고 새 20문항을 붙인 총 40문항(정답형 24, 거절형 16)입니다.
> - eval/rag_eval_sources.json은 새 문항의 PDF·쪽·조항·답안 요약·수동 검토 기준입니다. 첨부 문서 버전 기준이며 현행성 검증 결과가 아닙니다.
> - scripts/eval_rag.py의 기본 채점은 기존 literal입니다. --scoring normalized를 지정하면 공백·가운데점·천 단위 쉼표·퍼센트/%·km/킬로미터 표기를 통일합니다. 수치·단위·이하/초과 등은 바꾸지 않습니다.
> - --criteria eval/rag_eval_criteria.json은 문항별 must/forbid 강화 기준을 선택 적용합니다. A4는 시행규칙 제31조제1항과 제14호서식을 근거로 신ㆍ구 사업계획 관련 자료와 차고의 위치·수용능력 자료를 함께 요구합니다. 기존 문항 데이터와 literal 기본 판정은 바꾸지 않습니다.
> - --check-only는 JSON·문항 수·강화 기준 형식만 확인하고 검색·답변 모델을 실행하지 않습니다. 실제 정답률이나 거절률 결과가 아닙니다.
> - 실제 평가 결과 summary에 scoring_version·criteria_version·criteria_sha256·dataset_sha256을 기록합니다. 서로 다른 기준의 점수를 같은 조건의 성능 비교로 사용하지 않습니다.
> - 자동 판정은 키워드 포함 여부입니다. 부정 표현·조건 충족·순서·완전한 의미를 판정하지 않으며, cited는 보조 정보입니다. hallucinations도 금지어/거절 판정에 따른 지표이며 모든 허위 답변을 검출했다는 뜻은 아닙니다. 원문 근거로 사람의 검토를 병행합니다.
>
>
> ##### 2026-11-24 호환 보완
>
> - 정답형 gold_articles는 [{"document": "검색 문서명", "article": "조항 접두어"}]입니다. 정답 요지·정확한 호/목은 eval/rag_eval_sources.json에 별도로 기록합니다.
> - --retrieval-only는 정훈님 PR #27의 검색 전용 채점 기능과 같은 인터페이스를 유지합니다. --check-only는 모델 없이 형식만 검사하며 normalized 답변 채점과 검색 적중률은 별도 결과입니다.
> - 중복 문서 관리 409 오류의 파일명은 관리자에게만 표시합니다. 서버 경고는 중복 이름 조합이 바뀔 때 한 번 출력하며 해소 후 재발하면 다시 출력합니다. 충돌한 양쪽 파일을 검색에서 제외하는 동작은 유지합니다.
> - 외부 전송 정책의 최초 요청은 docs/requests/2026-11-24-kim.md에 기록돼 있습니다. 차단은 PR #32에서 구현·병합됐으며 현재 동작은 위 6절과 app/core/rag.py를 기준으로 합니다. 최초 요청 문서의 미구현 표시는 당시 기록입니다.
>
>
> #### 8. 권고의 `past_reviews` — 지난 검토 이력 (점검표 #9, P5)
>
> `POST /api/bus/advise`와 `POST /api/bus/advise/all`의 각 권고에 붙습니다. 같은 노선·같은 시간대·같은 요일유형(평일·토·일/공휴일)의 지난 권고 중 담당자가 승인·보류·반려한 것을 모읍니다 (`advisory_log`). DB에서는 권고 날짜까지의 검토를 최근 검토부터 최대 100건(`LIST_LIMIT_MAX`) 읽고, 요일유형으로 거른 뒤 최근 `PAST_REVIEW_LIMIT`=20건만 씁니다. DB가 없거나 이력이 없거나 이력 정리에 실패하면 `null`이고, 이때도 권고는 그대로 나갑니다.
>
> ```json
> "past_reviews": {
>   "basis": "...", "n": 2,
>   "counts": {"approved": 1, "held": 0, "rejected": 1},
>   "same_action": {"action": "keep", "n": 0, "counts": {...}},
>   "hindsight": {"increase_with_actual": 2, "declined_but_crowded": 0, "approved_not_crowded": 0},
>   "items": [{"id": 80, "date": "2026-10-27", "action": "increase", "review_status": "rejected",
>              "reviewer_note": "기사 수급 어려움", "actual_congestion": 0.709, "actual_crowded": false}],
>   "notes": ["같은 노선·시간대·요일유형의 지난 검토 2건: 승인 1 · 반려 1", "최근 사유 (2026-10-27 반려): 기사 수급 어려움"]
> }
> ```
>
> - **권고 숫자(운행횟수·간격·신뢰도)는 바꾸지 않습니다.** 판단 재료로만 보여 줍니다. 반려가 쌓였다고 증차를 자동으로 줄이면 실제로 붐비는데도 권고가 사라지는 되먹임이 생기기 때문입니다.
> - 같은 날 권고를 여러 번 만들어 검토했으면 그날의 마지막 검토 하나만 셉니다. 권고 날짜보다 뒤 날짜의 검토는 넣지 않습니다(시연에서 날짜를 앞으로 돌려도 "지난 이력"에 뒤 날짜가 섞이지 않게).
> - `same_action`: 이번 권고와 같은 종류(증차·감차·유지. `increase_limited`는 증차로 셈)의 지난 검토.
> - `actual_congestion`: 그날 그 시간대 실측 최대 혼잡도. 실측이 아직 없으면 `null`(화면에 "실측 전"). `actual_crowded`는 0.8(`CONGESTION_HIGH`) 이상.
> - `hindsight`: 실측이 있는 지난 증차 권고 중 반려·보류했는데 실제로 과밀이었던 날, 승인했는데 과밀이 아니었던 날의 수.
> - `items`는 최대 5건, `notes`는 화면에 그대로 보여 줄 문장입니다. 검토 사유는 `POST /api/advisories/{id}/review`의 `note`로 남깁니다 (권고 카드에 입력칸).
>
> #### 9. 2026-12-04 전체 점검 보완 (박성훈)
>
> 전체 서비스 점검에서 나온 입력 오류·표시 차이를 고쳤습니다. 응답 모양이 바뀐 곳은 아래뿐입니다.
>
> - `GET /api/advisories?limit=` · `GET /api/advisories/batches?limit=`: `limit`은 1~100(기본 20). 범위 밖이면 422 (예전엔 음수에서 500, 상한 없음)
> - `POST /api/{domain}/advise`: `llm`·`embedding` 값이 틀리면 422 `validation_error` (예전엔 500)
> - `GET /api/bus/overview`: 노선 하나만 데이터가 없으면 그 노선만 빼는 것은 그대로, **모든 노선이 없으면**(예측 범위 밖 등) 422 (예전엔 200 + 빈 `routes`)
> - `GET /api/bus/routes/{route}/timeseries`: `hours[]`에 `run` 추가 — 그 시각 출발 버스의 한 바퀴 운행시간. 시뮬레이션 `fleet.runtime`과 같은 모양·같은 값
>   ```
>   "run": {"minutes": 268, "fixed_minutes": 261, "source": "table", "asof": "2026-10-04", "weeks": 8}
>   ```
>   `source`: `table`(표의 실측 중앙값) · `table_filled`(이 시각 실측이 적어 노선 기본값) · `fixed`(표 없음). 화면 '배차 현황'이 이 값을 씀 (예전엔 노선 기본정보 고정값만 보여 시뮬레이션·최적화와 숫자가 달랐음)
> - 권고 `rationale`의 혼잡도 숫자: 소수 둘째 자리에서 **버림** (화면 `fmtCongestion`·챗봇과 같음). 반올림이라 0.995가 "1.00 (혼잡)"으로 나와 화면 0.99, 범례 '매우혼잡 1.00~'과 어긋났음
> - `POST /api/advisories/{id}/review`: 검토는 **권고 한 건에 한 번**. 이미 검토한 권고에 다시 보내면 409 `conflict` ("이미 보류한 권고입니다: …"), 이전 결정·사유는 그대로 (점검 8번. 예전엔 기록 없이 덮어씀 — '한 번' 규칙이 화면에만 있었음). 결정을 바꾸려면 권고를 다시 받아 검토합니다(권고의 `past_reviews`는 날짜마다 마지막 검토만 셈, 위 8번). '검토 전'일 때만 바꾸는 조건을 UPDATE 한 문장에 넣어 동시에 눌러도 하나만 남음. 화면은 409를 받으면 저장된 결정을 다시 받아 카드에 보여 줌
> - `POST /api/bus/optimize`의 `plan[].buses_needed`: 시뮬레이션 `fleet.buses_needed`와 같은 계산 (위 2번 참고, 점검 9번)
> - 검토자 역할 확인은 없음: 서비스에 로그인이 없어 누가 보냈는지 알 수 없음 (`reviewer`는 입력값 그대로). 범위 밖 한계로 둠
>
> #### 10. 2026-12-09 전체 리뷰 보완 (박성훈)
>
> 응답에 필드가 더해지기만 했습니다 (빠지거나 이름이 바뀐 것 없음).
>
> - `POST /api/bus/advise` · `/advise/all`의 `recommendation.fleet_limit`: 권고가 버스 대수를 맞춘 한도. 전 노선 최적화와 같이 `인가대수 − BUS_OPT_FLEET_MARGIN`(2)이고, 지금 이미 그보다 많이 쓰면 지금 대수. 인가대수를 모르면 `null`. 예전엔 권고만 인가대수를 끝까지 써서 같은 노선·시간에 권고는 "증차", 최적화는 "인가대수 한계로 유지"로 엇갈렸음
> - 같은 응답의 `congestion.thresholds.cut_max`: 감차 권고는 줄인 뒤 혼잡도가 이 값(`CONGESTION_CUT_MAX`=0.6, 최적화의 감차 조건) 이하인 만큼만 줄임. 예전엔 목표 혼잡도 0.7까지 줄였음
> - `POST /api/bus/guide`의 `not_running`: 경로 후보 가운데 그 시각에 탈 정류장을 지나는 버스가 없어서(막차가 지났거나 첫차 전) 뺀 수. `options`가 비었는데 1 이상이면 시간 때문에 못 찾은 것이라 챗봇·지도 팝업이 "N시에는 이 구간을 잇는 노선이 다니지 않습니다"를 덧붙임
> - 챗봇 날짜: "다음주 월요일" · "이번 주 금요일" · "지난주 토요일" · "수요일"을 읽음. 주는 월요일부터, 주를 말하지 않으면 오늘 또는 다가오는 그 요일

- 관련 문서: [CONTRIBUTING.md](https://github.com/hyeonmi999/dispatch-ai/blob/dev/CONTRIBUTING.md)
- 관련 문서: [docs/contracts.md](https://github.com/hyeonmi999/dispatch-ai/blob/dev/docs/contracts.md)
- 관련 문서: [AGENTS.md](https://github.com/hyeonmi999/dispatch-ai/blob/dev/AGENTS.md)
- 관련 문서: [docs/guides/common-rules.md](https://github.com/hyeonmi999/dispatch-ai/blob/dev/docs/guides/common-rules.md)
