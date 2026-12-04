---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/fetch_weather.py"
owners:
  - "박성훈"
features:
  - "F-01"
aliases:
  - "fetch_weather.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-01"
  - "owner/박성훈"
---

# scripts.fetch_weather

> [!info] 이 파일 한눈에
> **하는 일** — 기상청 지상(ASOS) 시간자료 수집 - 서울(108) 관측소
> **어느 기능의 일부인가** — [[F-01 승차·날씨 데이터 수집]] (초기 구현(공통))
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [scripts/fetch_weather.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_weather.py) (98줄)
- 계층: [[배치·도구]]
- 기능: [[F-01 승차·날씨 데이터 수집]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 의존

- 이 파일이 쓰는 것: [[app.config]]

## 쓰는 설정값

`DATA_GO_KR_API_KEY` · `INTERIM_DIR` — [[설정값 보기]]

## 주요 정의

- def [`fetch_range`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_weather.py#L27)
- def [`to_float`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_weather.py#L54)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_weather.py#L61)
