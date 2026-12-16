# 기능 목록

모든 기능에 ID를 붙였습니다. 구조도와 개인 가이드는 이 ID로 기능을 가리킵니다. F-0x는 1차 스프린트 전부터 있던 기능, F-1x·2x·3x는 1차 스프린트에 만든 기능입니다(모두 구현됨). 제출용 기능 정리는 [추적표](../submission/추적표.md)의 P/F/C/M/D 번호를 쓰고, 이 F-번호는 참고 열로 남습니다.

## 이미 있는 기능

| ID | 기능 | 하는 일 | 입력 → 출력 | 위치 |
|---|---|---|---|---|
| F-01 | 승차·날씨 데이터 수집 | 서울시 승차·운행 기록, 날씨, 노선 좌표를 받아 저장 | 공공데이터 API → `data/` | `scripts/download_seoul_bus.py`, `fetch_weather.py`, `fetch_route_geo.py` |
| F-02 | 승객 수 예측 | 노선·정류장·시간대별 승객 수를 21일 앞까지 예측 | 노선·날짜·시간 → 예상 승객 | `POST /api/bus/predict`, `app/domains/bus/forecaster.py` |
| F-03 | 구간별 혼잡도 계산 | 버스 1대당 승객 ÷ 정원(55명)으로 구간별 혼잡 정도 계산 | 예상 승객 + 운행횟수 → 혼잡도 | `app/domains/bus/advisor.py` `analyze_day()` |
| F-04 | 규칙 기반 배차 권고 | 혼잡도 0.8 이상이면 증차, 0.25 미만이면 감차 검토 | 노선·시간 → 권고 간격·근거 | `POST /api/bus/advise`, `/advise/all` |
| F-05 | 법규 질의응답 (RAG) | 법령·조례에서 근거 조항을 찾아 답변, 없으면 "찾을 수 없음" | 질문 → 답변 + 출처 | `POST /api/bus/ask`, `app/core/rag.py` |
| F-06 | 대시보드 화면 | 지도, 24시간 그래프, 권고 카드, 이력 패널 | API 응답 → 화면 | `frontend/src/` |
| F-07 | 권고 검토·이력 | 권고마다 담당자가 승인·보류·반려를 누르고, 그 상태를 권고 기록 테이블(`advisory_log`)에 저장 | 권고 → `advisory_log` | `POST /api/advisories/{id}/review` |

## 1차 스프린트에 만든 기능

난이도는 바이브 코딩 기준입니다. ★ 문서·설정 위주 · ★★ 기존 코드 재사용, 파일 1~2개 · ★★★ 새 기능 + 화면 또는 여러 파일 · ★★★★ 여러 기능 연결, 검증이 까다로움 · ★★★★★ 새 개념 학습 필요, 막히기 쉬움

| ID | 기능 | 하는 일 | 입력 → 출력 | 위치 | 담당 | 난이도 |
|---|---|---|---|---|---|---|
| F-11 | 승객 수 상한 예측 | "10번 중 9번은 이보다 적게 탄다"는 넉넉한 승객 수를 노선·시간대별로 계산 | 검증 기간 실제·예측 → 비율표 (합계 기준 + 최적화용 최대 혼잡 구간 기준 `peak`) | `scripts/calibrate_p90.py`, `models/bus/real/p90.json` | 박성훈 | ★★☆☆☆ |
| F-12 | 배차간격 변경 시뮬레이션 | 배차간격을 바꾸면 혼잡도가 어떻게 되는지 계산 | 노선·날짜·시간·간격 → 전후 혼잡도 | `POST /api/bus/simulate` | 박성훈 | ★★☆☆☆ |
| F-13 | 전 노선 배차 최적화 알고리즘 | 5개 노선 운행횟수를 차량 대수 안에서 한꺼번에 결정 | 날짜·시간대·가중치 → 노선별 권고 운행횟수 | `POST /api/bus/optimize` | 박성훈 | ★★★★★ |
| F-14 | 배차 방식 성능 비교 | 현행·규칙·최적화를 지난 두 달 실제 승객으로 채점 | 검증 기간 → 비교표 | `scripts/backtest.py`, `eval/results/backtest.json` | 박성훈 | ★★★★☆ |
| F-15 | 시뮬레이션·최적화 결과 화면 | F-12, F-13 결과를 보는 패널 2개 | API → 화면 | `frontend/src/components/` | 박성훈 | ★★★☆☆ |
| F-21 | 개발 룰·API 규격 확정 | 개발 룰과 API 입출력 형식을 확정 | → `CONTRIBUTING.md`, `docs/contracts.md` | 저장소 루트, `docs/` | 오정훈 | ★☆☆☆☆ |
| F-22 | 설치·실행 자동화 | Windows·Mac에서 똑같이 설치·실행 | → 설치·실행 스크립트 | `scripts/setup.*`, `run.*`, `docker/` | 오정훈 | ★★☆☆☆ |
| F-24 | 최적화·챗봇 이력 DB | 최적화(F-13)를 돌린 결과와 챗봇(F-25) 대화를 DB에 남겨 이력 보기·비교·검증에 사용 | 요청·응답 → `optimization_run`, `chat_log` | `app/db/database.py` | 오정훈 | ★★☆☆☆ |
| F-25 | 배차 상담 챗봇 | 질문을 보고 F-02·F-04·F-05·F-12·F-13을 골라 불러 답변 | 질문 → 답변 + 출처 + 호출 기록 | `POST /api/bus/chat`, `app/core/agent.py` | 오정훈 | ★★★★☆ |
| F-26 | 법규 답변 정확도 개선 | F-05가 틀린 문항 수정, 평가로 확인 | 평가셋 → 개선 전후 점수 | `app/core/rag.py`, `eval/results/` | 오정훈 | ★★★☆☆ |
| F-27 | 챗봇 대화 화면 | F-25 대화 패널, 출처·호출 기능 표시 | API → 화면 | `ChatPanel.vue` | 오정훈 | ★★☆☆☆ |
| F-28 | 버스 길안내 (챗봇) | 현재 위치나 출발 정류장에서 도착 정류장까지 직행·환승 한 번 경로를 찾고, 경로마다 예상 혼잡도·배차간격·대략의 시간을 알려 줌. 서울 버스 전체 노선에서 찾되 혼잡도는 예측하는 5개 노선에만 있음. 챗봇이 말로 설명하고 '지도로 보기'를 누르면 팝업 지도 | 출발·도착·날짜·시간 → 경로 목록 + 추천 | `POST /api/bus/guide`, `app/domains/bus/guide.py`, `GuideModal.vue` | 오정훈 | ★★★☆☆ |
| F-29 | 노선 정보 안내 (챗봇) | 노선의 기점·종점, 첫차·막차, 배차간격, 인가대수, 주요 정류장을 알려 줌 | 노선번호 → 노선 기본 정보 | `GET /api/bus/routes/{route}/info`, `app/domains/bus/adapter.py` | 오정훈 | ★☆☆☆☆ |
| F-31 | 법령·조례 문서 수집 | 배차·운행 변경 절차 문서 추가 | 법령·조례 PDF → `docs/bus/` | `docs/bus/`, `SOURCES.md` | 김주혜 | ★☆☆☆☆ |
| F-32 | 법규 질의응답 채점 문제집 | F-05·F-26을 채점할 문제 40개 | → `rag_eval.json` | `eval/` | 김주혜 | ★★☆☆☆ |
| F-33 | 챗봇 채점 문제집 | F-25가 맞는 기능을 부르는지 채점할 문제 15개 | → `agent_eval.json` | `eval/` | 김주혜 | ★☆☆☆☆ |
| F-34 | 발표 데모·전체 점검 | 발표 흐름 대본과 전체 기능 점검표 | → `demo-scenario.md` | `docs/` | 김주혜 | ★☆☆☆☆ |
| F-36 | 법규 문서 관리 백오피스 | 챗봇이 읽는 법령·조례 문서를 화면에서 추가·조회·수정·삭제 | 파일·제목·종류·등급 → 문서 목록, 검색 목록 재생성 | `/api/bus/documents`, `docs/bus/documents.json`, 문서 관리 화면 | 김주혜 | ★★★☆☆ |
| F-37 | 문서 열람 등급 제한 | 문서마다 공개·내부·제한 등급을 붙이고, 보는 사람 역할에 따라 볼 수 없는 문서는 답변 근거에서 뺌 | 질문 + 역할 → 허용 등급 문서로만 답변 | `app/core/rag.py` 검색 단계 | 김주혜 | ★★★☆☆ |
| F-35 | 보고서·발표자료 | F-14·F-32·F-33 결과로 보고서와 슬라이드 | 결과 파일 → 문서 | | 김주혜 | ★★☆☆☆ |

## F-번호 없이 나중에 붙은 기능

1차 스프린트 목록을 만든 뒤 추가된 기능입니다. 추적표 번호로 부릅니다.

| 추적표 | 기능 | 위치 |
|---|---|---|
| F5.3 · C5.2 | 주간 예측 오차 점검 → 재학습 권고 → 담당자 결정 (요청 R-3, PR #73) | `scripts/check_drift.py`, `app/domains/bus/drift.py`, `GET /api/bus/drift`, `POST /api/bus/drift/{check_id}/review`, 분석 탭 `DriftPanel.vue` |
| C5.2 | 모델 버전 보존·비교·되돌리기 | `scripts/train_bus.py` (`--rollback`), `app/domains/bus/model_versions.py` → `eval/results/model_compare_<버전>.json` |
| C2.4 | 시간대별 한 바퀴 운행시간 표 (이슈 #42) | `scripts/build_runtime_table.py`, `app/domains/bus/runtime.py` → `data/interim/runtime_table.parquet` |
| C4.4 · C4.5 | 상담 답변 평가 ("아니에요") 모으기 (PR #51) | `chat_feedback`, `scripts/export_chat_feedback.py` |
| 없음 (확장 비전) | 실시간 돌발·정체 알림·지도 도로 교통 띠 (TOPIS) | `app/domains/bus/topis.py`, `traffic.py`, `GET /api/bus/traffic/alerts`, `/traffic/snapshots`, 관제 탭 `TrafficPanel.vue` (README 3-3-2) |
