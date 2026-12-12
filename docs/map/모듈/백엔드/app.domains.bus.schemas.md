---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/schemas.py"
owners:
  - "박성훈"
  - "오정훈"
aliases:
  - "schemas.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "owner/박성훈"
  - "owner/오정훈"
---

# app.domains.bus.schemas

> [!info] 이 파일 한눈에
> **하는 일** — 버스 요청·응답 스키마 (response_model)
> **어느 기능의 일부인가** — 기능 목록에 직접 걸린 기능 없음 (여러 기능이 함께 쓰는 공용 파일)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 커밋으로 고친 사람 [[박성훈]], [[오정훈]]

- 원문: [app/domains/bus/schemas.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py) (579줄)
- 계층: [[도메인 계층]]
- 기능: —
- 고친 사람 (커밋 많은 순): [[박성훈]], [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2eschemas["bus.schemas"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2eschemas
    tests_n["테스트 2개가 import"]:::more -.-> n_app_2edomains_2ebus_2eschemas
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

- 이 파일이 쓰는 것: [[app.config]]
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]]

## 이 파일을 import하는 테스트

[[tests.test_contracts]] · [[tests.test_review_fixes]]

## 쓰는 설정값

`BUS_OPT_WEIGHTS` — [[설정값 보기]]

## 주요 정의

- class [`BusPredictRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L13)
- class [`BusGuideRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L23)
- class [`BusGuideStop`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L32)
- class [`BusGuideLeg`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L39)
- class [`BusGuideOption`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L64)
- class [`BusGuidePlace`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L79)
- class [`BusGuideWalkOnly`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L92)
- class [`BusGuideBasis`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L97)
- class [`BusGuideRecommendation`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L103)
- class [`BusGuideResponse`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L109)
- class [`BusRouteInfoRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L124)
- class [`BusRouteRunByHour`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L128)
- class [`BusRouteInfoResponse`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L140)
- class [`BusStopSearchItem`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L165)
- class [`BusAdviseAllRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L172)
- class [`BusAdviseRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L180)
- class [`BusSimulateRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L190)
- class [`BusIntervalState`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L197)
- class [`BusIntervalBounds`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L204)
- class [`BusRuntimeUsed`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L213)
- class [`BusFleetNeed`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L221)
- class [`BusPeakSegment`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L230)
- class [`BusSimulatedSegment`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L235)
- class [`BusSimulateResponse`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L244)
- class [`BusOptimizeWeights`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L264)
- class [`BusOptimizeRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L271)
    - [hours_in_range](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L278)
- class [`BusOptimizePlanItem`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L284)
- class [`BusOptimizeKpi`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L306)
- class [`BusOptimizeSkipped`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L317)
- class [`BusOptimizeRuntime`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L323)
- class [`BusOptimizeResponse`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L329)
- class [`BusOptimizeRun`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L349)
- class [`BusOptimizeRunList`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L362)
- class [`BusBacktestWindow`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L367)
- class [`BusBacktestMethod`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L373)
- class [`BusBacktestResponse`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L389)
- class [`BusDriftWindow`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L403)
- class [`BusDriftMetrics`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L409)
- class [`BusDriftCheckItem`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L423)
- class [`BusDriftReview`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L431)
- class [`BusDriftCheck`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L438)
- class [`BusDriftRules`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L458)
- class [`BusDriftList`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L464)
- class [`BusDriftReviewRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L470)
- class [`BusTrafficStop`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L480)
- class [`BusTrafficIncident`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L485)
- class [`BusTrafficRun`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L502)
- class [`BusTrafficSegment`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L519)
- class [`BusTrafficSlowLink`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L525)
- class [`BusTrafficRoute`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L534)
- class [`BusTrafficReady`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L544)
- class [`BusTrafficCriteria`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L551)
- class [`BusTrafficResponse`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L558)
- class [`BusTrafficSnapshot`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L570)
- class [`BusTrafficSnapshotList`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/schemas.py#L577)
