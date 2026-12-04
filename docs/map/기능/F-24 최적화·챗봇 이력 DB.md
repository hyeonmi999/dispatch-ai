---
generated: dispatch-ai-vault
kind: "기능"
id: "F-24"
owner: "오정훈"
group: "화면·이력"
aliases:
  - "F-24"
tags:
  - "dispatch-ai/기능"
  - "feature/F-24"
  - "group/화면이력"
  - "owner/오정훈"
  - "layer/저장"
---

# F-24 최적화·챗봇 이력 DB

> [!info] 한눈에
> **하는 일** — 최적화(F-13)를 돌린 결과와 챗봇(F-25) 대화를 DB에 남겨 이력 보기·비교·검증에 사용
> **입력 → 출력** — 요청·응답 → `optimization_run`, `chat_log`
> **담당** [[오정훈]] · **묶음** [[기능별 보기|화면·이력]] · **난이도** ★★☆☆☆
> **위치 (기능 목록 원문)** — `app/db/database.py`

## 동선 (화면 → API → 코드 → 저장)

기능 목록과 코드에서 이은 개념 동선입니다. 실제 호출 순서는 [[요청 흐름 보기]]에 있습니다.

```mermaid
flowchart LR
    n_GET_20_2fapi_2fbus_2foptimize_2fruns["GET /api/bus/optimize/runs"]:::api
    n_GET_20_2fapi_2fbus_2foptimize_2fruns --> n_app_2edb_2edatabase
    n_GET_20_2fapi_2fbus_2foptimize_2fruns --> n_app_2edb_2erepository
    n_GET_20_2fapi_2fbus_2foptimize_2fruns -.저장.-> n_t_5foptimization_5frun[("optimization_run")]:::db
    n_app_2edb_2edatabase["database"]:::code
    n_app_2edb_2erepository["repository"]:::code
    classDef fe fill:#e8f0fe,stroke:#4a6fa5
    classDef api fill:#fff4e0,stroke:#c08a2e
    classDef code fill:#eaf6ea,stroke:#4a8a4a
    classDef db fill:#f3e8f8,stroke:#8a4a9a
```

## 코드 위치 (계층별)

- [[API 계층]]: [[app.domains.bus.adapter]]
- [[저장 계층]]: [[app.db.database]] · [[app.db.repository]]
- [[저장 계층]] 테이블: [[DB chat_log|chat_log]] · [[DB optimization_run|optimization_run]]

## API

| 메서드·경로 | 처리 함수 | 설명 | 부르는 화면 |
|---|---|---|---|
| `GET /api/bus/optimize/runs` | [[app.domains.bus.adapter]] [`optimize_runs`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L441) | 최적화 실행 이력 (최근부터) | [[OptimizePanel.vue]] |

## 호출 그림 (코드에서 자동)

API 처리 함수에서 시작해 이름으로 하나로 정해지는 호출만 3단계까지 이었습니다. 애매한 호출은 그리지 않아 빠진 선이 있을 수 있습니다. 코드가 바뀌면 다시 만들 때 함께 바뀝니다.

### `GET /api/bus/optimize/runs`

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2eadapter_2eoptimize_5fruns["GET /api/bus/optimize/runs"]:::me
    n_app_2edb_2erepository_2elist_5foptimization_5fruns["db.repository<br/>list_optimization_runs"]:::db
    n_app_2edomains_2ebus_2eadapter_2eoptimize_5fruns --> n_app_2edb_2erepository_2elist_5foptimization_5fruns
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

## 확인 방법

- 테스트: [[tests.test_optimize]]
- 테스트 연결 규칙: 이 기능의 API를 부르거나 핵심 모듈을 import하는 테스트 + 따로 지정한 테스트

## 다른 기능과 주고받기

| 보내는 쪽 | 받는 쪽 | 무엇을 |
|---|---|---|
| [[F-13 전 노선 배차 최적화 알고리즘]] (박성훈) | [[F-24 최적화·챗봇 이력 DB]] (오정훈) | 최적화 결과를 optimization_run 이력으로 (P-2) |
| [[R-3 모델 점검·재학습 권고]] (박성훈) | [[F-24 최적화·챗봇 이력 DB]] (오정훈) | 재학습 권고 검토를 retrain_review에 저장 |

## 이 기능이 나오는 곳

- AI 신뢰 장치: [[AI 신뢰 장치 보기#개인 위치는 남기지 않음|개인 위치는 남기지 않음]]

## 원문 (담당자가 쓴 문서에서 그대로 옮김)

펼쳐서 읽습니다. 링크는 기준 커밋의 GitHub 원문입니다.

> [!quote]- 담당 가이드: Step 2. 최적화·챗봇 이력 DB (F-24) · [원문](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/docs/guides/guide-ai-platform-oh.md)
> - 할 일: 최적화를 돌린 결과와 챗봇 대화를 DB에 한 줄씩 저장한다. 나중에 이력 화면에서 다시 보거나, 틀린 답을 찾거나, 발표에서 사용 기록을 보여 줄 때 쓴다.
> - 결과물: 저장 테이블 2개
> - 확인: 최적화·챗봇을 한 번씩 쓰고 DB에 기록이 생기는지, DB를 꺼도 기능은 그대로 되는지 확인하면 완료
>
> <details markdown="1">
> <summary>기술 세부 내용 (테이블 설명)</summary>
>
> 지금 있는 테이블 (수정하지 않음)
>
> | 테이블 | 언제 한 줄이 생기나 | 쓰는 기능 | 무엇에 쓰나 |
> |---|---|---|---|
> | `prediction_log` | 승객 예측 기능을 부를 때 | F-02 | 예측값·작년 값·실제값 비교 |
> | `advisory_log` | 배차 권고를 부를 때 (노선 하나에 한 줄) | F-04, F-07 | 권고 내용과 담당자의 승인·보류·반려 상태 저장. 이력 화면이 읽음 |
> | `advisory_batch` | 전체 노선 권고를 부를 때 | F-04 | 같은 시간대 5개 노선 권고를 한 묶음으로 연결 |
> | `qa_log` | 법규 질의응답을 부를 때 | F-05 | 질문·답변·출처·응답 시간 |
>
> 새로 만들 테이블
>
> | 테이블 | 언제 한 줄이 생기나 | 쓰는 기능 | 저장할 것 | 무엇에 쓰나 |
> |---|---|---|---|---|
> | `optimization_run` | 최적화를 부를 때 | F-13, F-15 | 날짜·시간대·가중치, 노선별 추천 횟수, 붐빔 전후 수치, 버스가 모자란 곳, 계산 시간 | 결과 이력 보기, 가중치만 바꾼 결과 비교, 발표 자료 |
> | `chat_log` | 챗봇이 답할 때 | F-25, F-27 | 질문, 답변, 부른 기능 목록, 출처, 숫자 검증 통과 여부, 응답 시간 | 챗봇이 어떤 기능을 불렀는지 확인, 틀린 답 찾기 |
>
> - 만드는 법: `app/db/database.py`에 기존 `AdvisoryLog` 클래스처럼 추가 (id, created_at, JSON 컬럼). 새 테이블은 서버를 켤 때 `create_all`이 자동 생성.
> - 저장 함수: `app/db/repository.py`
>
> </details>

