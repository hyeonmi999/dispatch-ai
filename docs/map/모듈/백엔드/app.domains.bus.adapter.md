---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/adapter.py"
owners:
  - "박성훈"
  - "오정훈"
  - "김주혜"
features:
  - "F-29"
aliases:
  - "adapter.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-29"
  - "owner/박성훈"
  - "owner/오정훈"
---

# app.domains.bus.adapter

> [!info] 이 파일 한눈에
> **하는 일** — BusAdapter: 예측·권고·시뮬·최적화·길안내·노선 정보 + /api/bus 전용 라우터(지도·차트·문서·점검)
> **어느 기능의 일부인가** — [[F-29 노선 정보 안내 (챗봇)]] (오정훈)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[박성훈]], [[오정훈]], [[김주혜]]

- 원문: [app/domains/bus/adapter.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py) (656줄)
- 계층: [[도메인 계층]]
- 기능: [[F-29 노선 정보 안내 (챗봇)]]
- 고친 사람 (커밋 많은 순): [[박성훈]], [[오정훈]], [[김주혜]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::me
    n_app_2edomains["domains"]:::code --> n_app_2edomains_2ebus_2eadapter
    n_scripts_2eeval_5fagent["eval_agent"]:::code --> n_app_2edomains_2ebus_2eadapter
    n_scripts_2eeval_5fbaseline["eval_baseline"]:::code --> n_app_2edomains_2ebus_2eadapter
    n_scripts_2eeval_5fdocument_5faccess["eval_document_access"]:::code --> n_app_2edomains_2ebus_2eadapter
    n_scripts_2eeval_5fguide_5fbaseline["eval_guide_baseline"]:::code --> n_app_2edomains_2ebus_2eadapter
    n_scripts_2eeval_5frouter["eval_router"]:::code --> n_app_2edomains_2ebus_2eadapter
    n_app_2edomains_2ebus_2eadapter --> n_app_2ecore_2edocuments["core.documents"]:::code
    n_app_2edomains_2ebus_2eadapter --> n_app_2ecore_2edomain["core.domain"]:::code
    n_app_2edomains_2ebus_2eadapter --> n_app_2ecore_2ehistory["core.history"]:::code
    n_app_2edomains_2ebus_2eadapter --> n_app_2ecore_2eschemas["core.schemas"]:::code
    n_app_2edomains_2ebus_2eadapter --> n_app_2edb_2edatabase["db.database"]:::db
    n_app_2edomains_2ebus_2eadapter --> n_app_2edb_2erepository["db.repository"]:::db
    n_app_2edomains_2ebus_2eadapter --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    n_app_2edomains_2ebus_2eadapter --> n_app_2edomains_2ebus_2ebacktest["bus.backtest"]:::code
    n_app_2edomains_2ebus_2eadapter --> n_app_2edomains_2ebus_2ecalibration["bus.calibration"]:::code
    n_app_2edomains_2ebus_2eadapter --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_app_2edomains_2ebus_2eadapter --> more_d["… 외 10개"]:::more
    tests_n["테스트 2개가 import"]:::more -.-> n_app_2edomains_2ebus_2eadapter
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

## 여기서 정의한 API

| 메서드·경로 | 처리 함수 | 설명 | 기능 | 저장 |
|---|---|---|---|---|
| `GET /api/bus/documents` | [`list_documents`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L452) | 법규 문서 목록 | [[F-36 법규 문서 관리 백오피스\|F-36]] | — |
| `POST /api/bus/documents` | [`create_document`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L457) | 법규 문서 추가 | [[F-36 법규 문서 관리 백오피스\|F-36]] | — |
| `PUT /api/bus/documents/{file}` | [`update_document`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L467) | 법규 문서 수정 | [[F-36 법규 문서 관리 백오피스\|F-36]] | — |
| `DELETE /api/bus/documents/{file}` | [`delete_document`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L472) | 법규 문서 삭제 | [[F-36 법규 문서 관리 백오피스\|F-36]] | — |
| `GET /api/bus/meta` | [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L477) | 데이터 기간·노선·평가 지표 | [[F-02 승객 수 예측\|F-02]] | — |
| `GET /api/bus/routes/{route}/geometry` | [`geometry`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L489) | 노선 경로·정류소·구간 좌표 | [[F-06 대시보드 화면\|F-06]] | — |
| `GET /api/bus/routes/{route}/timeseries` | [`timeseries`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L497) | 24시간 실제·예측·베이스라인 | [[F-02 승객 수 예측\|F-02]] | — |
| `GET /api/bus/routes/{route}/stops` | [`stops`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L522) | 시간대 정류장별 승차·구간 혼잡도 | [[F-03 구간별 혼잡도 계산\|F-03]] | — |
| `POST /api/bus/advise/all` | [`advise_all`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L546) | 선택 시간대 전체 노선 배차 권고 (needs_review) | [[F-04 규칙 기반 배차 권고\|F-04]] | [[DB advisory_batch\|advisory_batch]] [[DB advisory_log\|advisory_log]] |
| `POST /api/bus/simulate` | [`simulate_interval`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L566) | 배차간격 변경 시뮬레이션 (needs_review) | [[F-12 배차간격 변경 시뮬레이션\|F-12]] | — |
| `POST /api/bus/optimize` | [`optimize_dispatch`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L570) | 전 노선 배차 최적화 (needs_review) | [[F-13 전 노선 배차 최적화 알고리즘\|F-13]] | [[DB optimization_run\|optimization_run]] |
| `GET /api/bus/backtest` | [`backtest`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L577) | 배차 방식 성능 비교 (F-14 결과 파일) | [[F-14 배차 방식 성능 비교\|F-14]] | — |
| `GET /api/bus/optimize/runs` | [`optimize_runs`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L586) | 최적화 실행 이력 (최근부터) | [[F-13 전 노선 배차 최적화 알고리즘\|F-13]] [[F-24 최적화·챗봇 이력 DB\|F-24]] | [[DB optimization_run\|optimization_run]] |
| `GET /api/bus/drift` | [`drift_checks`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L595) | 예측 오차 점검과 재학습 권고 (요청 R-3, 최근 기간부터) | [[R-3 모델 점검·재학습 권고\|R-3]] | [[DB retrain_review\|retrain_review]] |
| `POST /api/bus/drift/{check_id}/review` | [`review_drift`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L607) | 재학습 권고에 대한 담당자 결정 (승인·보류·반려) | [[R-3 모델 점검·재학습 권고\|R-3]] | [[DB retrain_review\|retrain_review]] |
| `GET /api/bus/overview` | [`overview`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L624) | 전체 노선 구간별 혼잡도 (지도) | [[F-03 구간별 혼잡도 계산\|F-03]] | — |
| `GET /api/bus/stops/search` | [`stop_search`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L632) | 정류장 이름 검색 (길안내 입력용) | [[F-28 버스 길안내 (챗봇)\|F-28]] | — |
| `GET /api/bus/routes/{route}/info` | [`route_info_api`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L636) | 노선 기본 정보 (기점·종점·첫차·막차·배차간격·주요 정류장) | [[F-29 노선 정보 안내 (챗봇)\|F-29]] | — |
| `POST /api/bus/guide` | [`guide_route`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L640) | 버스 길안내 (직행·1회 환승, 혼잡도 반영) | [[F-28 버스 길안내 (챗봇)\|F-28]] | — |
| `GET /api/bus/traffic/alerts` | [`traffic_alerts`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L645) | 실시간 사고·정체 알림 (TOPIS, needs_review). 배차는 바꾸지 않음 | [[P-9 실시간 사고·정체 알림\|P-9]] | — |
| `GET /api/bus/traffic/snapshots` | [`traffic_snapshots`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L652) | 받아 둔 실시간 기록 (최근부터) | [[P-9 실시간 사고·정체 알림\|P-9]] | — |

## 의존

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.documents]] · [[app.core.domain]] · [[app.core.history]] · [[app.core.schemas]] · [[app.db.database]] · [[app.db.repository]] · [[app.domains.bus.advisor]] · [[app.domains.bus.backtest]] · [[app.domains.bus.calibration]] · [[app.domains.bus.data]] · [[app.domains.bus.drift]] · [[app.domains.bus.features]] · [[app.domains.bus.forecaster]] · [[app.domains.bus.guide]] · [[app.domains.bus.optimizer]] · [[app.domains.bus.review_history]] · [[app.domains.bus.schemas]] · [[app.domains.bus.simulator]] · [[app.domains.bus.topis]] · [[app.domains.bus.traffic]]
- 이 파일을 쓰는 것: [[app.domains]] · [[scripts.eval_agent]] · [[scripts.eval_baseline]] · [[scripts.eval_document_access]] · [[scripts.eval_guide_baseline]] · [[scripts.eval_router]]

## 이 파일을 import하는 테스트

[[tests.test_bus_documents]] · [[tests.test_route_info_runtime]]

## 쓰는 설정값

`BUS_RUNTIME_WEEKS` · `DOCUMENT_LIST_LIMIT` · `DOCUMENT_LIST_MAX_LIMIT` · `DRIFT_LIST_LIMIT` · `DRIFT_MAE_RATIO` · `DRIFT_MIN_DAYS` · `DRIFT_P90_COVERAGE_MIN` · `GUIDE_DATE_FALLBACK_WEEKS` · `GUIDE_SEARCH_LIMIT_MAX` · `LIST_LIMIT_MAX` · `MAX_DOCUMENT_BYTES` · `OPTIMIZE_RUNS_LIMIT` · `ROUTE_INFO_KEY_STOPS` · `ROUTE_INFO_PLAN_LOOKBACK_DAYS` · `TOPIS_DIR` · `TOPIS_SNAPSHOT_LIMIT` — [[설정값 보기]]

## 주요 정의

- class [`BusAdapter`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L64)
    - [startup](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L83) · [info](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L98) · [targets](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L104) · [route_names](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L107) · [simulate](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L116) · [optimize](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L125) · [guide_engine](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L139) · [guide](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L142) · [_route_row](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L164) · [drift](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L181) · [route_info](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L187) · [_run_by_hour](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L208) · [_departures](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L230) · [_plan_weekday](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L238) · [_other_route_info](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L256) · [_require_model](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L278) · [_require_p90](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L282) · [_check_route](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L289) · [predict](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L297) · [advise](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L350) · [review_history](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L361) · [traffic](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L389) · [_traffic_plan](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L392) · [traffic_alerts](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L427) · [router](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L446)

## 이 파일이 나오는 곳

- 요청 흐름: [[요청 흐름 보기#배차 권고|배차 권고]]
- 요청 흐름: [[요청 흐름 보기#버스 길안내|버스 길안내]]
- 요청 흐름: [[요청 흐름 보기#전 노선 배차 최적화|전 노선 배차 최적화]]
- 요청 흐름: [[요청 흐름 보기#배차간격 시뮬레이션|배차간격 시뮬레이션]]
