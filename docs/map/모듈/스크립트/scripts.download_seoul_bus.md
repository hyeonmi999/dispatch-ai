---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/download_seoul_bus.py"
owners:
  - "박성훈"
features:
  - "F-01"
aliases:
  - "download_seoul_bus.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-01"
  - "owner/박성훈"
---

# scripts.download_seoul_bus

> [!info] 이 파일 한눈에
> **하는 일** — 서울 열린데이터광장 버스 승객/운행 데이터 다운로드 + 노선 필터링
> **어느 기능의 일부인가** — [[F-01 승차·날씨 데이터 수집]] (초기 구현(공통))
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [scripts/download_seoul_bus.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/download_seoul_bus.py) (186줄)
- 계층: [[배치·도구]]
- 기능: [[F-01 승차·날씨 데이터 수집]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 주요 정의

- def [`resolve_route_ids`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/download_seoul_bus.py#L70)
- def [`download_zip`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/download_seoul_bus.py#L83)
- def [`filter_csv`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/download_seoul_bus.py#L99)
- def [`process`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/download_seoul_bus.py#L108)
- def [`merge_parts`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/download_seoul_bus.py#L136)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/download_seoul_bus.py#L162)
