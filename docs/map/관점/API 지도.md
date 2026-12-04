---
generated: dispatch-ai-vault
kind: "관점"
tags:
  - "dispatch-ai/관점"
---
[[00 홈|← 홈]] · 관점: **API 지도**

# API 지도

코드의 라우터 데코레이터에서 뽑은 엔드포인트 34개입니다. 화면 열은 `frontend/src/api.js` 함수를 쓰는 컴포넌트, 테스트 열은 그 경로를 부르는 테스트 파일입니다.

## 공통 — api {domain} …

| 메서드·경로 | 처리 함수 | 설명 | 기능 | 화면 | 테스트 | 저장 |
|---|---|---|---|---|---|---|
| `GET /api/health` | [[app.api.routes]] [`health`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L52) | — | [[F-00 공통 플랫폼·도메인 확장\|F-00]] | [[Dashboard.vue]] | [[tests.test_bus_documents]] | — |
| `GET /api/domains` | [[app.api.routes]] [`domains`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L62) | — | [[F-00 공통 플랫폼·도메인 확장\|F-00]] | [[Dashboard.vue]] | [[tests.test_api]] | — |
| `GET /api/{domain}/schema` | [[app.api.routes]] [`schema`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L67) | — | [[F-00 공통 플랫폼·도메인 확장\|F-00]] | [[ComingSoon.vue]] | [[tests.test_api]] | — |
| `POST /api/{domain}/predict` | [[app.api.routes]] [`predict`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L77) | 수요 예측 | [[F-02 승객 수 예측\|F-02]] | — | [[tests.test_api]] [[tests.test_chat]] | [[DB prediction_log\|prediction_log]] |
| `GET /api/{domain}/knowledge-status` | [[app.api.routes]] [`knowledge_status`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L93) | 문서 검색 색인 갱신 필요 여부 | [[F-05 법규 질의응답 (RAG)\|F-05]] | [[AskPanel.vue]] [[ChatPanel.vue]] | [[knowledgeStatus.test.mjs]] [[tests.test_bus_documents]] | — |
| `POST /api/{domain}/ask` | [[app.api.routes]] [`ask`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L99) | 규정 질의응답 (근거 문서·조항 포함) | [[F-05 법규 질의응답 (RAG)\|F-05]] | [[AskPanel.vue]] | [[knowledgeStatus.test.mjs]] [[tests.test_api]] [[tests.test_bus_documents]] | [[DB qa_log\|qa_log]] |
| `POST /api/{domain}/advise` | [[app.api.routes]] [`advise`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L115) | 배차 권고 (needs_review) | [[F-04 규칙 기반 배차 권고\|F-04]] | — | [[tests.test_api]] | [[DB advisory_log\|advisory_log]] |
| `POST /api/{domain}/chat` | [[app.api.routes]] [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L131) | 배차 상담 챗봇 (needs_review) | [[F-25 배차 상담 챗봇\|F-25]] | [[ChatPanel.vue]] | [[knowledgeStatus.test.mjs]] [[tests.test_api]] [[tests.test_chat]] [[tests.test_chat_drift]] [[tests.test_chat_router_llm]] [[tests.test_chat_routing_f33]] [[tests.test_guide]] | [[DB chat_log\|chat_log]] |
| `POST /api/{domain}/chat/{chat_id}/feedback` | [[app.api.routes]] [`chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L146) | 챗봇 답변 평가 (도움이 됐어요 / 아니에요) | [[E-6 챗봇 답변 평가\|E-6]] | [[ChatPanel.vue]] | [[tests.test_chat_feedback]] | [[DB chat_feedback\|chat_feedback]] [[DB chat_log\|chat_log]] |
| `GET /api/{domain}/chat/feedback` | [[app.api.routes]] [`chat_feedback_list`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L162) | 평가가 달린 챗봇 대화 (helpful=false면 '아니에요'만 — 다음 문제집의 후보) | [[E-6 챗봇 답변 평가\|E-6]] | — | [[tests.test_chat_feedback]] | [[DB chat_feedback\|chat_feedback]] [[DB chat_log\|chat_log]] |

## 이력 — api advisories …

| 메서드·경로 | 처리 함수 | 설명 | 기능 | 화면 | 테스트 | 저장 |
|---|---|---|---|---|---|---|
| `GET /api/advisories` | [[app.api.routes]] [`advisories`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L172) | — | [[F-07 권고 검토·이력\|F-07]] | — | — | [[DB advisory_log\|advisory_log]] |
| `GET /api/advisories/batches` | [[app.api.routes]] [`advisory_batches`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L177) | 권고 이력 (시간대별 전체 노선 권고 묶음) | [[F-07 권고 검토·이력\|F-07]] | [[HistoryPanel.vue]] | — | [[DB advisory_batch\|advisory_batch]] |
| `GET /api/advisories/batches/{batch_id}` | [[app.api.routes]] [`advisory_batch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L182) | 묶음 1건의 노선별 권고 | [[F-07 권고 검토·이력\|F-07]] | [[HistoryPanel.vue]] | — | [[DB advisory_batch\|advisory_batch]] [[DB advisory_log\|advisory_log]] |
| `GET /api/advisories/{advisory_id}` | [[app.api.routes]] [`advisory_detail`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L192) | — | [[F-07 권고 검토·이력\|F-07]] | — | — | [[DB advisory_log\|advisory_log]] |
| `POST /api/advisories/{advisory_id}/review` | [[app.api.routes]] [`review`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L202) | — | [[F-07 권고 검토·이력\|F-07]] | [[AdviceCard.vue]] | — | [[DB advisory_log\|advisory_log]] |

## 버스 전용 — api bus …

| 메서드·경로 | 처리 함수 | 설명 | 기능 | 화면 | 테스트 | 저장 |
|---|---|---|---|---|---|---|
| `GET /api/bus/documents` | [[app.domains.bus.adapter]] [`list_documents`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L311) | 법규 문서 목록 | [[F-36 법규 문서 관리 백오피스\|F-36]] | [[DocumentAdminPanel.vue]] | [[tests.test_api]] [[tests.test_bus_documents]] [[tests.test_review_fixes]] | — |
| `POST /api/bus/documents` | [[app.domains.bus.adapter]] [`create_document`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L316) | 법규 문서 추가 | [[F-36 법규 문서 관리 백오피스\|F-36]] | [[DocumentAdminPanel.vue]] | [[tests.test_api]] [[tests.test_bus_documents]] [[tests.test_review_fixes]] | — |
| `PUT /api/bus/documents/{file}` | [[app.domains.bus.adapter]] [`update_document`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L326) | 법규 문서 수정 | [[F-36 법규 문서 관리 백오피스\|F-36]] | [[DocumentAdminPanel.vue]] | [[tests.test_bus_documents]] | — |
| `DELETE /api/bus/documents/{file}` | [[app.domains.bus.adapter]] [`delete_document`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L331) | 법규 문서 삭제 | [[F-36 법규 문서 관리 백오피스\|F-36]] | [[DocumentAdminPanel.vue]] | [[tests.test_bus_documents]] | — |
| `GET /api/bus/meta` | [[app.domains.bus.adapter]] [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L336) | 데이터 기간·노선·평가 지표 | [[F-02 승객 수 예측\|F-02]] | [[Dashboard.vue]] | [[tests.test_api]] [[tests.test_chat]] [[tests.test_chat_router_llm]] [[tests.test_chat_routing_f33]] [[tests.test_guide]] [[tests.test_guide_walk]] [[tests.test_optimize]] [[tests.test_review_fixes]] [[tests.test_simulate]] | — |
| `GET /api/bus/routes/{route}/geometry` | [[app.domains.bus.adapter]] [`geometry`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L348) | 노선 경로·정류소·구간 좌표 | [[F-06 대시보드 화면\|F-06]] | [[Dashboard.vue]] | [[tests.test_guide]] [[tests.test_guide_walk]] [[tests.test_review_fixes]] | — |
| `GET /api/bus/routes/{route}/timeseries` | [[app.domains.bus.adapter]] [`timeseries`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L356) | 24시간 실제·예측·베이스라인 | [[F-02 승객 수 예측\|F-02]] | [[Dashboard.vue]] | — | — |
| `GET /api/bus/routes/{route}/stops` | [[app.domains.bus.adapter]] [`stops`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L378) | 시간대 정류장별 승차·구간 혼잡도 | [[F-03 구간별 혼잡도 계산\|F-03]] | [[Dashboard.vue]] | — | — |
| `POST /api/bus/advise/all` | [[app.domains.bus.adapter]] [`advise_all`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L402) | 선택 시간대 전체 노선 배차 권고 (needs_review) | [[F-04 규칙 기반 배차 권고\|F-04]] | [[AdvicePanel.vue]] | [[tests.test_api]] | [[DB advisory_batch\|advisory_batch]] [[DB advisory_log\|advisory_log]] |
| `POST /api/bus/simulate` | [[app.domains.bus.adapter]] [`simulate_interval`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L421) | 배차간격 변경 시뮬레이션 (needs_review) | [[F-12 배차간격 변경 시뮬레이션\|F-12]] | [[WhatIfPanel.vue]] | [[tests.test_chat]] [[tests.test_optimize]] [[tests.test_simulate]] | — |
| `POST /api/bus/optimize` | [[app.domains.bus.adapter]] [`optimize_dispatch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L425) | 전 노선 배차 최적화 (needs_review) | [[F-13 전 노선 배차 최적화 알고리즘\|F-13]] | [[OptimizePanel.vue]] | [[tests.test_chat]] [[tests.test_optimize]] | [[DB optimization_run\|optimization_run]] |
| `GET /api/bus/backtest` | [[app.domains.bus.adapter]] [`backtest`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L432) | 배차 방식 성능 비교 (F-14 결과 파일) | [[F-14 배차 방식 성능 비교\|F-14]] | [[BacktestPanel.vue]] | [[tests.test_backtest_api]] | — |
| `GET /api/bus/optimize/runs` | [[app.domains.bus.adapter]] [`optimize_runs`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L441) | 최적화 실행 이력 (최근부터) | [[F-13 전 노선 배차 최적화 알고리즘\|F-13]] [[F-24 최적화·챗봇 이력 DB\|F-24]] | [[OptimizePanel.vue]] | [[tests.test_optimize]] | [[DB optimization_run\|optimization_run]] |
| `GET /api/bus/drift` | [[app.domains.bus.adapter]] [`drift_checks`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L450) | 예측 오차 점검과 재학습 권고 (요청 R-3, 최근 기간부터) | [[R-3 모델 점검·재학습 권고\|R-3]] | [[DriftPanel.vue]] | [[tests.test_drift]] | [[DB retrain_review\|retrain_review]] |
| `POST /api/bus/drift/{check_id}/review` | [[app.domains.bus.adapter]] [`review_drift`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L462) | 재학습 권고에 대한 담당자 결정 (승인·보류·반려) | [[R-3 모델 점검·재학습 권고\|R-3]] | [[DriftPanel.vue]] | [[tests.test_drift]] | [[DB retrain_review\|retrain_review]] |
| `GET /api/bus/overview` | [[app.domains.bus.adapter]] [`overview`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L476) | 전체 노선 구간별 혼잡도 (지도) | [[F-03 구간별 혼잡도 계산\|F-03]] | [[Dashboard.vue]] | — | — |
| `GET /api/bus/stops/search` | [[app.domains.bus.adapter]] [`stop_search`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L484) | 정류장 이름 검색 (길안내 입력용) | [[F-28 버스 길안내 (챗봇)\|F-28]] | — | [[tests.test_guide]] | — |
| `GET /api/bus/routes/{route}/info` | [[app.domains.bus.adapter]] [`route_info_api`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L488) | 노선 기본 정보 (기점·종점·첫차·막차·배차간격·주요 정류장) | [[F-29 노선 정보 안내 (챗봇)\|F-29]] | — | [[tests.test_api]] [[tests.test_guide]] | — |
| `POST /api/bus/guide` | [[app.domains.bus.adapter]] [`guide_route`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L492) | 버스 길안내 (직행·1회 환승, 혼잡도 반영) | [[F-28 버스 길안내 (챗봇)\|F-28]] | — | [[tests.test_api]] [[tests.test_guide]] [[tests.test_guide_walk]] [[tests.test_review_fixes]] | — |

규칙 (CONTRIBUTING·AGENTS): 라우터에 로직을 두지 않음 · 새 엔드포인트는 `response_model` · 오류는 `{status, detail}` · 목록은 `limit` 상한 · 권고·최적화 응답에는 `needs_review: true` · 응답 필드를 바꾸면 `docs/contracts.md`와 화면을 같은 PR에서.
