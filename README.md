# 통합 배차 AI Agent (Dispatch AI)

> AI서비스사례연구 기말 프로젝트 · 조 **Oh!gimbak** · 1차 스프린트 **버스 배차**

서울 시내버스 배차 담당자가 3주 뒤 어느 노선, 어느 시간이 붐빌지 미리 보고, 인가대수 안에서 버스를 어디에 넣고 뺄지 정하도록 돕는 서비스입니다. 숫자는 코드와 DB가 계산하고, LLM은 찾은 규정을 설명하며, 결정은 담당자가 합니다. 그래서 모든 권고에는 `needs_review=true`가 붙습니다.

| 과밀 시간대 | 3주 앞 승객 예측 오차 | 규정 질문 정답 | 상담 질문 정답 |
|:---:|:---:|:---:|:---:|
| **18.41% → 7.37%** | **5.72명 → 3.88명** | **1 → 18** / 24문항 | **0 → 39** / 39문항 |
| 현행 배차표 대비, 운행 +5.0% | 작년 같은 요일 대비 −32.1% | 같은 Qwen3-1.7B에 검색을 붙여서 | 같은 질문을 기능 호출과 문장 틀로 답해서 |

- 과밀 비율은 2026-09-30 ~ 12-06(67일, 6,498개 시간대), 예측 오차는 2026-09-01 ~ 12-06(940,885행)에서 쟀습니다. 규정·상담은 기간이 아니라 문제집(40문항 · 39문항)으로 채점했습니다.
- 값은 모두 결과 파일에서 가져왔습니다. 예측 오차는 `models/bus/real/metrics.json`(Release 묶음), 나머지는 [eval/results/](eval/results/)에 있습니다.
- 과밀 7.37%는 계획에 쓴 운행시간으로 잰 값입니다. 그날 실제 운행시간으로 다시 재면 335 노선·일 중 24일은 인가대수를 넘습니다([9장](#9-한계와-다음-스프린트)).

```mermaid
flowchart LR
    D["공개 데이터<br/>승차 · 운행 · 재차인원 · 날씨"] --> P["① 승객 예측<br/>XGBoost, 3주 앞"]
    P --> C["② 구간 혼잡도<br/>버스 1대당 승객 ÷ 정원 55명"]
    C --> A["③ 배차 권고 · 최적화<br/>인가대수 안에서"]
    A --> R["④ 규정 근거<br/>조항 검색"]
    R --> H["⑤ 담당자 검토<br/>승인 · 보류 · 반려"]
    H -. "지난 검토 이력 표시" .-> A
    C --> G["시민 길안내<br/>덜 붐비는 경로"]
```

**목차** · [1. 아키텍처](#1-아키텍처) · [2. 폴더 구조](#2-폴더-구조) · [3. 실행 방법](#3-실행-방법) · [4. 데이터](#4-데이터) · [5. 수요 예측 모델](#5-수요-예측-모델) · [6. API](#6-api) · [7. 화면과 LLM](#7-화면과-llm) · [8. 검증](#8-검증) · [9. 한계와 다음 스프린트](#9-한계와-다음-스프린트) · [10. 팀원 역할](#10-팀원-역할) · [11. 코드 출처](#11-코드-출처)

실험 과정과 설정 비교표 전체는 [docs/guides/readme-detail.md](docs/guides/readme-detail.md)에 있습니다. AI 코딩 도구로 작업한다면 [AGENTS.md](AGENTS.md)부터 읽게 하세요.

---

## 무엇을 푸는가

| 번호 | 담당자·시민이 겪는 일 | 이 서비스가 주는 것 | 화면 |
|---|---|---|---|
| P1 | 3주 뒤 어디가 붐빌지 알 수 없다 | 정류장·시간대별 승객 예측과 상한(P90), 구간 혼잡도 | 관제 |
| P2 | 버스를 어디에 넣고 뺄지 손으로 정한다 | 노선별 권고, 간격 시뮬레이션, 전 노선 최적화 | 배차 계획 |
| P3 | 근거 규정을 따로 찾는다 | 조항을 인용한 답, 근거가 없으면 "찾을 수 없음" | 규정 검토 |
| P5 | 지난 판단이 다음 판단으로 이어지지 않는다 | 승인·보류·반려 이력, 주간 오차 점검과 재학습 결정 | 배차 계획 · 분석 |
| P6 | 시민은 지금 오는 버스의 혼잡도만 안다 | 혼잡도를 반영한 길안내 | 상담 · 지도 |

상담 탭(F4)은 P1~P3·P6을 한 창에서 말로 묻는 창구입니다. 그래서 따로 두었던 P4는 2026-12-11 추적표 정리 때 없앴습니다. 번호는 [제출 추적표](docs/submission/추적표.md)와 같습니다.

---

## 1. 아키텍처

위에서 아래로 사용자, 화면, API, 업무 흐름, 데이터입니다. 파란 상자는 코드와 DB, 노란 상자는 LLM, 초록 상자는 사람이 하는 일입니다. LLM은 규정 답변 요약과 상담 기능 고르기(선택, 기본은 끔) 두 곳에만 있습니다.

```mermaid
flowchart TB
    subgraph U["사용자"]
        U1["배차 담당자"]
        U2["시민"]
    end
    subgraph FE["화면 · Vue 3"]
        T1["관제"]
        T2["배차 계획"]
        T3["규정 검토"]
        T4["상담 · 지도"]
        T5["분석"]
    end
    subgraph API["API · FastAPI"]
        A1["/predict · /overview"]
        A2["/advise · /simulate · /optimize"]
        A3["/ask · /documents"]
        A4["/chat"]
        A6["/guide"]
        A5["/advisories · /drift"]
    end
    subgraph W["업무 흐름"]
        W1["① 승객 예측 · 상한 · 혼잡도"]
        W2["② 규칙 권고 · 시뮬레이션 · 정수계획 최적화"]
        W3["③ 규정 검색 · 열람 등급 필터"]
        L3["③ 답변 요약<br/>Qwen3-1.7B"]
        W4["④ 경로 탐색 · 혼잡도 붙이기"]
        L4["④ 기능 고르기<br/>규칙 + LLM(선택)"]
        H5["⑤ 승인 · 보류 · 반려<br/>재학습 결정"]
    end
    subgraph DATA["데이터"]
        D1["서울 열린데이터 · 기상청<br/>주 1회 갱신"]
        D2["법령 · 조례 9, 보도자료 8"]
        D3[("MariaDB<br/>이력 표 8개")]
        D4["모델 파일<br/>현재 + 직전"]
    end
    U1 --> T1 & T2 & T3 & T4 & T5
    U2 --> T4
    T1 --> A1 --> W1
    T2 --> A2 --> W2
    T3 --> A3 --> W3 --> L3
    T4 --> A4 --> L4
    T4 --> A6 --> W4
    L4 -. "기능 호출" .-> W2
    L4 -.-> W1 & W3 & W4
    T5 --> A5 --> H5
    W1 --> W2
    W2 --> W3
    D1 --> W1
    D4 --> W1
    D2 --> W3
    W1 & W2 & L3 & L4 & H5 --> D3
    classDef code fill:#dbeafe,stroke:#1e40af,color:#111
    classDef llm fill:#fef3c7,stroke:#b45309,color:#111
    classDef human fill:#dcfce7,stroke:#15803d,color:#111
    class W1,W2,W3,W4,A1,A2,A3,A4,A5,A6,D1,D2,D3,D4 code
    class L3,L4 llm
    class H5,U1,U2 human
```

| 누가 | 하는 일 |
|---|---|
| 코드 · DB | 승객 예측, 혼잡도, 권고 규칙, 정수계획 최적화, 경로 탐색, 규정 검색, 열람 등급 필터. 숫자가 든 답은 문장 틀로 만듭니다 |
| LLM | 찾은 조항을 요약해 규정 질문에 답합니다. 상담에서는 키워드 규칙이 모를 때 기능 이름만 고릅니다(선택). 숫자·순위·추천은 만들지 않습니다 |
| 사람 | 권고마다 승인·보류·반려와 사유를 남기고, 재학습 권고를 승인하거나 보류합니다 |

### 요청 흐름 — 배차 권고 `/api/bus/advise`

```mermaid
sequenceDiagram
    actor M as 배차 담당자
    participant S as 화면
    participant A as API
    participant F as 예측 저장소
    participant K as 규정 검색
    participant DB as MariaDB
    M->>S: 노선 · 날짜 · 시간 선택
    S->>A: POST /api/bus/advise
    A->>F: 정류장별 예상 승차 조회
    F-->>A: 승차 예측
    A->>A: 구간 혼잡도 계산<br/>증차 · 감차 · 유지 판단
    A->>K: 권고 유형에 맞는 질문
    K-->>A: 근거 조항 (문서명 · 조)
    A->>DB: 권고 저장 (needs_review)
    A-->>S: 혼잡도 · 권고 간격 · 근거 · 신뢰도
    M->>S: 승인 · 보류 · 반려 + 사유
    S->>A: POST /api/advisories/{id}/review
    A->>DB: 검토 결과 저장
    A-->>S: 저장 결과
```

- 혼잡도 = 버스 1대당 재차인원 ÷ 정원 55명. 0.45 미만 여유, 0.8 미만 보통, 1.0 미만 혼잡, 그 이상 매우혼잡입니다.
- 가장 붐비는 구간이 0.8 이상이면 증차(목표 0.7), 0.25 미만이면 감차 검토, 그 밖은 유지입니다.
- 권고 간격은 노선의 최소·최대 배차간격 안으로, 버스 대수는 인가대수 − 2대 안으로 제한합니다.

### 규정 질문 `/api/bus/ask`

```mermaid
flowchart LR
    Q["질문 + 역할"] --> F["열람 등급 필터<br/>시민: 공개<br/>직원: 공개 · 내부<br/>관리자: 전부"]
    F --> S["조항 검색<br/>bge-m3 + FAISS"]
    S --> T{"검색 점수<br/>0.55 이상?"}
    T -- "아니오" --> N["찾을 수 없음<br/>LLM을 부르지 않음"]
    T -- "예" --> L["LLM이 조항 요약"]
    L --> O["답 + 출처 조항 원문"]
    classDef llm fill:#fef3c7,stroke:#b45309,color:#111
    class L llm
```

### 상담 `/api/bus/chat`

```mermaid
flowchart TB
    Q["질문"] --> K{"키워드 규칙이<br/>기능을 아는가?"}
    K -- "예" --> V["값 뽑기<br/>노선 · 날짜 · 시간 · 간격"]
    K -- "아니오" --> R["LLM이 기능 이름만 고름<br/>(선택, 기본은 끔)"]
    R --> V
    V --> M{"빠진 값이<br/>있는가?"}
    M -- "예" --> B["되묻기"]
    M -- "아니오" --> C["기능 호출<br/>예측 · 권고 · 규정 · 길안내<br/>시뮬레이션 · 최적화 · 노선 정보 · 오차 점검"]
    C --> W["문장 틀로 답 작성"]
    W --> N["숫자 검증<br/>답 속 숫자가 모두 기능 결과에 있는가"]
    N --> O["답 + 부른 기능 + 근거"]
    classDef llm fill:#fef3c7,stroke:#b45309,color:#111
    class R llm
```

### 새 도메인 추가

공통 계층(예측·규정 검색·권고)은 도메인과 무관하게 만들었습니다. 물류와 서비스 기사 출동은 인터페이스만 두었고 API는 `501 not_implemented`를 돌려줍니다.

1. `app/domains/<name>/adapter.py`에 `DomainAdapter`를 상속한 클래스를 만듭니다.
2. `app/domains/__init__.py`의 `register_all()`에 한 줄 등록합니다.
3. `docs/<name>/`에 규정 문서를 넣으면 `/api/<name>/ask`가 동작합니다.

---

## 2. 폴더 구조

```
dispatch-ai/
├── app/
│   ├── main.py · config.py     앱 생성, 설정값 한 곳
│   ├── api/routes.py           공통 API (예측 · 규정 · 권고 · 상담 · 이력)
│   ├── core/                   공통 계층: rag.py · llm.py · advisor.py · agent.py · prompts.py
│   ├── domains/bus/            버스: 예측 · 혼잡도 · 권고 · 시뮬레이션 · 최적화 · 길안내 · 오차 점검
│   ├── domains/logistics/ · field_service/   인터페이스만 (501)
│   └── db/                     SQLAlchemy async 모델 · 저장소
├── scripts/                    데이터 수집 · 학습 · 채점 · 설치 · 실행
├── frontend/                   Vue 3 + Vite 패널 대시보드
├── docs/                       규정 문서(bus/), 규격, 가이드, 계획서, 작업 기록, 제출 문서
├── eval/                       문제집과 채점 결과
├── tests/                      pytest (합성 데이터)
└── data/ · models/ · vectorstore/ · hf_models/   생성물, 커밋 제외
```

---

## 3. 실행 방법

```mermaid
flowchart LR
    A["① 설치<br/>setup 스크립트"] --> B["② 데이터<br/>Release 묶음 풀기"]
    B --> C["③ 실행<br/>run 스크립트"]
    C --> D["화면<br/>localhost:5173"]
    C --> E["API 문서<br/>localhost:8000/docs"]
```

### 3-0. 사전 준비

Python 3.11 또는 3.12, Node.js 20 이상, Docker Desktop이 필요합니다. macOS는 `brew install libomp`를 한 번 실행합니다.

### 3-1. 설치

가상환경, 패키지, 프론트 패키지, `.env`, 데이터 확인까지 한 번에 합니다. 여러 번 실행해도 됩니다.

```bash
bash scripts/setup.sh        # macOS
.\scripts\setup.ps1         # Windows PowerShell
```

발표 환경을 그대로 맞추려면 버전을 고정한 `requirements.lock.windows-cu124.txt`, `requirements.lock.macos.txt`로 설치합니다.

### 3-2. 합성 데이터로 바로 실행

실데이터와 API 키 없이 전체 흐름을 돌려 볼 수 있습니다. `.env`에서 `DATA_MODE=sample`로 두고 3-4로 넘어갑니다.

```bash
python scripts/make_sample_data.py
python scripts/train_bus.py --mode sample
python scripts/calibrate_p90.py --mode sample
python scripts/build_index.py
```

### 3-3. 실데이터로 실행

[Release `data-snapshot-20261217`](https://github.com/hyeonmi999/dispatch-ai/releases/tag/data-snapshot-20261217)의 묶음 3개를 프로젝트 루트에서 풉니다. 실측은 2026-12-06까지, 예측은 12-27까지 들어 있습니다.

```bash
tar -xzf dispatch-ai-data.tar.gz
tar -xzf dispatch-ai-models.tar.gz
tar -xzf dispatch-ai-vectorstore.tar.gz
```

직접 수집하고 학습하는 순서는 [상세 문서 3-3](docs/guides/readme-detail.md#3-3-실데이터로-실행)에 있습니다.

### 3-3-1. 길안내를 서울 버스 전체 노선으로 (선택)

`.env`에 `DATA_GO_KR_API_KEY`가 있으면 `setup` 스크립트가 723개 노선의 정류장과 시간표를 받습니다. 따로 받으려면 `python scripts/fetch_network_stops.py`를 실행합니다(약 5분).

### 3-3-2. 관제 화면의 실시간 돌발·정체 (선택)

[Release `topis-data-20261128`](https://github.com/hyeonmi999/dispatch-ai/releases/tag/topis-data-20261128)의 묶음을 풀면 키 없이 "기록 다시 보기"로 사고·정체 알림과 지도의 도로 교통 띠를 볼 수 있습니다. `.env`에 `SEOUL_OPEN_API_KEY`를 넣으면 실시간으로 받습니다. 경우별 안내는 [상세 문서 3-3-2](docs/guides/readme-detail.md#3-3-2-선택-관제-화면의-실시간-돌발정체-topis)에 있습니다.

### 3-4. 서버 실행

MariaDB, API 서버(8000), 화면(5173)을 한 번에 띄웁니다.

```bash
bash scripts/run.sh          # macOS
.\scripts\run.ps1           # Windows PowerShell
```

- DB가 꺼져 있어도 API는 동작하고, 응답의 `db_saved`로 저장 여부를 알려 줍니다.
- 로컬 LLM은 팀 공통 Qwen3-1.7B이고 첫 질문 때 올라옵니다. 평가 숫자는 모두 이 모델 기준입니다.
- LLM을 `openai`로 고르면 `.env`의 `OPENAI_API_KEY`가 필요합니다. 없으면 400과 안내 문구를 돌려줍니다.
- MariaDB 포트(3379)는 내 PC(`127.0.0.1`)에만 엽니다.

### 3-5. 테스트

```bash
python -m pytest -q          # 587개, 합성 데이터로 LLM과 외부 연결 없이 돕니다
cd frontend && npm run build
```

---

## 4. 데이터

| 데이터 | 출처 | 쓰는 곳 |
|---|---|---|
| OA-21219 정류장별 승차 (1일 1시간) | 서울 열린데이터광장 | 예측 대상 |
| OA-21220 정류장별 운행횟수 | 〃 | 입력(배차 계획), 혼잡도 분모 |
| OA-21218 구간별 재차인원 | 〃 | 승차 → 구간 재차인원 환산, 실제 혼잡도 |
| OA-21217 구간별 운행시간 | 〃 | 시간대별 한 바퀴 운행시간 → 필요한 버스 대수 |
| 버스노선 기본정보 · 노선 ID | 〃 | 배차간격 범위, 인가대수 |
| 기상청 ASOS 서울(108) | 공공데이터포털 | 기온 · 강수 · 습도 |
| 버스노선정보조회 · 정류소정보조회 | 공공데이터포털 | 지도, 길안내 |
| 한국 공휴일 | `holidays` 패키지 | 공휴일 · 연휴 전날 |

- 대상은 5개 노선(143 · 272 · 160 · 150 · 271)이고 기간은 2024-08-26 ~ 2026-12-06입니다.
- 원천에 값이 비정상인 날(승차 집계 누락, 운행 중단 등)은 자동으로 찾아 결측으로 처리하고, 화면에 "실측 제외"로 알립니다.

### 규정 문서 (`docs/bus/`)

| 문서 | 받는 곳 |
|---|---|
| 여객자동차 운수사업법 · 시행령 · 시행규칙 | [국가법령정보센터](https://www.law.go.kr) |
| 서울시 시내버스 준공영제 운영 조례 등 조례 | [자치법규정보시스템](https://www.elis.go.kr) |
| 서울시 교통 보도자료 8건 | `python scripts/fetch_press_docs.py` |

법령은 조항(제N조) 단위로, 긴 조문은 항·호·목 단위로 나눠 색인합니다. 문서마다 열람 등급(공개·내부·제한)이 있고, 역할이 볼 수 없는 문서는 근거로 쓰지 않습니다.

---

## 5. 수요 예측 모델

| 항목 | 내용 |
|---|---|
| 예측 대상 | 노선 · 정류장 · 시간대별 승차 승객 수 |
| 입력 | 노선 · 정류장, 시간 · 요일 · 공휴일 · 방학, 날씨, 운행횟수, 3~6주 전 같은 요일·시간 값, 작년 같은 주 값 |
| 모델 | XGBoost, 학습 2년치 |
| 기준선 | 작년 같은 요일·같은 시간대 승객 수 |
| 예측 범위 | 실측 마지막 날 + 21일 (지금은 12/27까지) |

서울시 승객 데이터는 주 단위로, 주가 끝나고 8일 뒤에 공개됩니다. 가장 최근 실측이 늘 8~14일 전이라, 입력을 모두 21일 이상 과거 값으로 잡아 오늘과 그 뒤까지 예측합니다.

### 시간 순서 분할

| 구간 | 기간 | 용도 |
|---|---|---|
| train | 2024-10-07 ~ 2026-08-17 | 학습 |
| early stop | 2026-08-18 ~ 08-31 | 트리 수 결정 |
| valid | 2026-09-01 ~ 12-06 | 최종 평가 (추석 포함) |
| forecast | 2026-12-07 ~ 12-27 | 향후 21일 예측 |

무작위로 나누지 않습니다. 모든 과거 값 입력이 21일 이상 전인지 테스트로 확인하고, 학습 코드가 구간 순서를 assert합니다.

### 검증 결과 (`models/bus/real/metrics.json`)

| 단위 | 모델 MAE | 기준선 MAE | 개선 | 모델 WAPE | 기준선 WAPE |
|---|---|---|---|---|---|
| 정류장 · 시간대 (n=940,885) | **3.88명** | 5.72명 | **32.1%** | 26.6% | 39.2% |
| 노선 전체 · 시간대 합계 (n=9,659) | **78.3명** | 155.1명 | **49.5%** | **5.5%** | 10.9% |

- 추석 앞뒤 3주를 빼도 노선·시간 합계 MAE가 30.8% 낮습니다 (WAPE 5.0%, 기준선 7.2%).
- 혼잡 단계는 79.8%를 정확히 맞히고, 두 단계 이상 틀리는 경우는 0.6%입니다.
- 전 노선 최적화는 평균이 아니라 상한(P90)으로 증차를 판단합니다. 자세한 설명은 [docs/guides/prediction-error.md](docs/guides/prediction-error.md)에 있습니다.

### 데이터 갱신 (주 1회)

```mermaid
flowchart TB
    N["매주 월요일<br/>새 주 공개"] --> DL["받기"]
    DL --> CK["오차 점검<br/>3주 전 예측 vs 새 실측"]
    CK --> J{"평가 때 오차의<br/>1.2배를 넘는가?"}
    J -- "아니오" --> OK["정상 기록"]
    J -- "예" --> RC["재학습 권고"]
    RC --> HM["담당자가<br/>승인 · 보류"]
    HM --> TR["재학습<br/>직전 모델 보존"]
    TR --> CP{"직전 모델보다<br/>나빠졌는가?"}
    CP -- "예" --> RB["되돌리기<br/>담당자가 실행<br/>(--rollback)"]
    CP -- "아니오" --> UP["상한표 · 성능 비교 갱신"]
    classDef human fill:#dcfce7,stroke:#15803d,color:#111
    class HM,RB human
```

지금까지 점검한 9주는 모두 기준 안이었습니다(0.98~1.07배).

```bash
python scripts/download_seoul_bus.py --seqs 261214 --append                      # 새 주 추가
python scripts/download_seoul_bus.py --datasets OA-21217 --seqs 261214 --append  # 운행시간
python scripts/check_drift.py                # 재학습 전에: 오차 점검 → eval/results/drift/
python scripts/fetch_weather.py --start 2024-08-01
python scripts/train_bus.py --mode real      # 직전 모델 보존, 끝나면 같은 행으로 비교. 나빠졌으면 --rollback
python scripts/calibrate_p90.py              # 상한 비율표
python scripts/backtest.py                   # 배차 방식 성능 비교
```

---

## 6. API

무엇을 보내면 무엇이 오는지 업무 말로 적었습니다. 전체 목록과 예시는 서버의 `/docs`, 형식은 [docs/contracts.md](docs/contracts.md)에 있습니다.

| 업무 | 보내는 것 | 받는 것 | API | 기능 |
|---|---|---|---|---|
| 붐빌 곳 보기 | 노선 · 날짜 · 시간 | 승객 수 · 상한(P90) · 구간 혼잡도 | `POST /api/bus/predict` | F1.1~F1.3 |
| 지도 · 그래프 | 날짜 · 시간 | 노선별 혼잡 구간, 24시간 추이 | `GET /api/bus/overview` · `/routes/{노선}/timeseries` | F1.3 F1.4 |
| 배차 권고 | 노선 · 날짜 · 시간 | 증차 · 감차 · 유지, 판단 근거, 지난 검토 이력 | `POST /api/bus/advise` · `/advise/all` | F2.1 F5.2 |
| 간격 바꿔 보기 | 노선 · 시간 · 새 배차간격 | 바뀐 혼잡도, 필요한 버스 대수 | `POST /api/bus/simulate` | F2.2 |
| 전 노선 최적화 | 날짜 · 시간대 | 노선·시간별 운행횟수, 필요 대수 / 인가대수 | `POST /api/bus/optimize` | F2.3 F2.4 |
| 규정 질문 | 질문 · 역할 | 답과 근거 조항, 못 찾으면 거절 | `POST /api/bus/ask` | F3.1 F3.3 |
| 문서 관리 | 파일 · 종류 · 열람 등급 | 문서 목록, 검색 반영 여부 | `GET · POST · PUT · DELETE /api/bus/documents` | F3.2 |
| 상담 | 대화 | 고른 기능과 답, 부른 기능 표시 | `POST /api/bus/chat` | F4.1 |
| 권고 검토 | 승인 · 보류 · 반려 + 사유 | 저장 결과 (한 권고에 한 번) | `POST /api/advisories/{id}/review` | F5.1 |
| 오차 점검 | 점검 결과에 대한 결정 | 재학습 승인 · 보류 기록 | `GET /api/bus/drift` · `POST …/review` | F5.3 |
| 길안내 | 출발 · 도착 · 날짜 · 시간 | 경로별 예상 혼잡도 · 배차간격 · 시간 | `POST /api/bus/guide` | F6.1 |

- 권고와 최적화 응답에는 `needs_review: true`가 붙습니다.
- 오류는 `{"status", "detail"}` 형식이고, 목록 조회에는 `limit` 상한이 있습니다.
- 호출은 `prediction_log` · `advisory_log` · `advisory_batch` · `qa_log` · `chat_log` · `chat_feedback` · `optimization_run` · `retrain_review` 8개 표에 남습니다.

---

## 7. 화면과 LLM

### 화면 (Vue 3 + Vite)

| 탭 | 보는 것 |
|---|---|
| 관제 | 서울 지도 노선도(구간별 혼잡도 색), 24시간 그래프, 선택 시간대 전체 노선 권고, 실시간 돌발·정체 |
| 배차 계획 | 전 노선 최적화 표(지금 → 권고 운행횟수), 배차간격 시뮬레이션 |
| 규정 검토 | 권고 카드와 근거, 규정 질문, 권고 이력 |
| 상담 | 배차 상담 챗봇, 길안내 지도 팝업 |
| 분석 | 모델 성능, 배차 방식 성능 비교, 주간 오차 점검 |
| 발표 | 지도와 핵심 지표만 크게 |

패널은 끌어서 옮기고 크기를 바꿀 수 있고, 배치와 주간/야간 테마는 브라우저에 저장됩니다. 혼잡도는 색과 함께 항상 글자로도 표시합니다. 컴포넌트는 Naive UI, 그래프는 ECharts, 지도는 Leaflet을 썼습니다.

### LLM 튜닝 — 모르면 모른다고 답하게

로컬 Qwen3-1.7B 하나로, 모델을 키우지 않고 문서 나누기와 프롬프트를 고쳐 맞췄습니다. 첫 20문항 문제집 기준입니다.

| 단계 | 답변 정확 | 거절 정확 | 지어낸 답 | 결과 파일 |
|---|---|---|---|---|
| 1. 기준선 (조 단위로 나눔) | 9/12 | 6/8 | 2 | `1_base_qwen1.7b.json` |
| 2. 항 · 호 · 목 단위로 나눔 + 프롬프트 강화 | 6/12 | 8/8 | 0 | `2_chunk_prompt_qwen1.7b.json` |
| 4. 2 + LoRA 파인튜닝 | 6/12 | 8/8 | 0 | `4_lora_qwen1.7b.json` |
| 6. 2 + 프롬프트 규칙 추가 | 10/12 | 7/8 | 1 | `6_prompt_rules_qwen1.7b.json` |
| **7. 6 + 거절 표현 보강 (팀 공통 설정)** | **10/12** | **8/8** | **0** | `7_prompt_rules_refusal_hints_qwen1.7b.json` |

단계 번호는 결과 파일 번호와 같습니다. 문제집을 40문항으로 늘린 뒤의 결과는 [8. 검증](#8-검증)에 있습니다.

---

## 8. 검증

모든 값은 같은 평가 구간·같은 문제집에서 기준선과 나란히 쟀습니다. 결과 파일은 [eval/results/](eval/results/)에 있고, 예측 오차 `metrics.json`만 `models/bus/real/`(Release 묶음)에 있습니다.

| 무엇을 | 기준선 | 이 서비스 | 결과 파일 |
|---|---|---|---|
| 과밀 시간대 비율 | 현행 배차표 18.41% | **7.37%** (운행 +5.0%) | `backtest.json` |
| 3주 앞 승객 예측 오차 | 작년 같은 요일 5.72명 | **3.88명** (−32.1%) | `metrics.json` |
| 규정 24문항 정답 | Qwen3-1.7B 단독 1 · 범용 대형 모델 단독 6 | **18** | `rag40_qwen1.7b_1` · `baseline_*` |
| 근거 없는 규정 질문 거절 (16문항) | Qwen3-1.7B 단독 12 · 범용 대형 모델 단독 9 | **15** | `rag40_qwen1.7b_1` · `baseline_qwen1.7b_1` · `baseline_fable_2` |
| 상담 39문항 정답 | Qwen3-1.7B 단독 0 · 범용 대형 모델 단독 9 | **39** | `baseline_qwen1.7b_1` · `baseline_fable_2` |
| 상담 기능 고르기 (처음 보는 86문장) | – | **72.1%**, LLM을 켜면 83.7% | `router_rescore_fresh_rev1` |
| 길안내 추천이 바뀐 202건의 실제 혼잡도 | 가장 빠른 경로 0.65 | **0.45** (200건이 덜 붐빔, 평균 +1.9분). 비교할 수 있는 1,269건 전체로는 0.43 → 0.40 | `guide_baseline_2` |
| 역할이 볼 수 없는 문서가 근거로 나온 횟수 | 필터 없으면 25회 | **0회** (격리 합성 자료 시험 20건) | `document_access_20261204` |
| 주간 오차 점검 | 기준 1.2배 | **9주 모두 기준 안** | `eval/results/drift/` |
| 요청 1건당 외부 API 비용 | – | **0원** (OpenAI를 켜면 최대 0.48원) | `cost_estimate_1` |

| 확인 항목 | 결과 |
|---|---|
| 새 가상환경에 설치한 뒤 이 문서대로 백엔드 · 화면 실행 | ✅ |
| 합성 데이터만으로 학습 → 예측 → 규정 질문 → 권고 | ✅ pytest 자동 검증 |
| 시간 순서 분할, 미래 값 누수 없음 | ✅ assert + 테스트 |
| 규정 답에 출처 첨부, 근거 없으면 "찾을 수 없음" | ✅ |
| Qwen3 ↔ OpenAI 전환, 키가 없으면 분명한 오류 | ✅ |
| 예측 · 권고 · 질문 · 상담 이력을 MariaDB에 저장 | ✅ |
| `.env` · 데이터 · 모델은 커밋하지 않음 | ✅ 데이터는 Release 첨부 |
| 자동 테스트 | ✅ 587개 통과 |

---

## 9. 한계와 다음 스프린트

**한계** (전체 목록은 [상세 문서 9장](docs/guides/readme-detail.md#9-한계와-다음-단계))

- **버스 대수**: 최적화 계획은 시간대별 운행시간 표로 짭니다. 그날 실제 운행시간으로 다시 재면 335 노선·일 중 24일은 인가대수를 넘습니다(14일은 1대 이하, 21일은 272번). 사고·공사 같은 그날의 정체는 반영하지 않습니다 (`runtime_compare_4`).
- **남는 과밀 7%**: 최적화 뒤에도 남는 과밀은 3주 앞 예측이 빗나간 칸과, 최소 배차간격·인가대수에 막혀 더 넣을 수 없는 칸입니다 (`backtest.json`).
- **길안내 소요 시간**: 시간표 기준이고, 실제 도착 시각으로 확인한 값이 아닙니다. 비교는 예측하는 5개 노선이 함께 다니는 구간만 했습니다 (`guide_baseline_2`).
- **문서 열람 등급**: 로그인 없이 요청의 역할 값으로만 거릅니다. 시험도 합성 문서 3개로 필터만 확인했습니다 (`document_access_20261204`).

**다음 스프린트**

| 단계 | 내용 |
|---|---|
| 지금 (MVP) | 서울 시내버스 5개 노선의 예측 → 권고 · 최적화 → 근거 → 검토 |
| 다음 스프린트 | 쌓인 승인 · 반려 기록을 다음 권고의 근거로 쓰고, 버스 위치 정보로 실시간 차량 위치를 지도에 겹칩니다 |
| 확장 | 같은 공통 계층 위에 물류(화물 차량)와 서비스 기사 출동 도메인을 올립니다 |

---

## 10. 팀원 역할

구성 요소(C) 번호는 [제출 추적표](docs/submission/추적표.md) 1절과 같습니다. 각자 `feat/이름-기능` 브랜치에서 작업하고 `dev`로 PR을 올리며, PR은 1명 이상 리뷰한 뒤 병합하는 것을 원칙으로 했습니다. 리뷰 없이 병합된 PR은 이슈로 사후 검토했습니다(예: #100 README → #102).

| 팀원 | 구성 요소 | 맡은 일 |
|---|---|---|
| 박성훈 | C1 · C2 · C5 | 승객 수 예측 · 상한 (XGBoost, P90) / 시뮬레이션 · 전 노선 최적화 (CP-SAT) / 성능 비교 · 오차 점검 · 재학습 · 데이터 갱신 / 관제 · 배차 계획 · 분석 화면 / 추적표 · 평가 기준 · 제출 문서 |
| 오정훈 | C3 · C4 · C6 | 규정 검색 · 답변 (RAG) · 외부 전송 차단 / 배차 상담 챗봇 · 노선 정보 / 혼잡도를 고려한 길안내 / LLM 단독 · 길안내 기준선 채점 / 설치 · 이력 DB |
| 김주혜 | C3 | 법규 · 서식 자료 수집과 출처 목록 / 법규 문서 · 문서 관리 · 열람 등급 검증 / 규정 · 상담 채점 문제집 / 시연 대본 · 보고서 |

| 구성 요소 | 내용 |
|---|---|
| C1 | 예측 모델 · 혼잡도 계산 · 예측 API · 관제 화면 |
| C2 | 규칙 권고 · 시뮬레이터 · 정수계획 최적화 · 운행시간 표 |
| C3 | 검색(RAG) · 로컬 LLM · 문서 목록 · 문서 관리 API |
| C4 | 질문 분류(라우터) · 기능 호출 · 대화 기록 |
| C5 | 검토 API · 권고 이력 DB · 오차 점검 · 직전 모델 보존 |
| C6 | 경로 탐색 · 혼잡도 붙이기 · 길안내 API · 지도 팝업 |

각자 한 작업은 [docs/worklog/](docs/worklog/README.md)에 있습니다.

---

## 11. 코드 출처

**직접 작성**: 이 저장소의 코드(`app/`, `scripts/`, `frontend/src/`, `tests/`)는 모두 팀이 직접 작성했습니다. AI 코딩 도구를 함께 썼고, 도구에 주는 작업 지침은 [AGENTS.md](AGENTS.md)에 있습니다.

**가져다 쓴 외부 오픈소스**: 아래는 패키지로 설치해 쓰며, 소스를 복사해 넣지 않았습니다. 목록은 `requirements.txt`·`frontend/package.json` 기준입니다.

| 분야 | 오픈소스 | 라이선스 | 어디에 |
|---|---|---|---|
| API 서버 | FastAPI · Uvicorn · Pydantic · python-dotenv · python-multipart | MIT · BSD-3 · MIT · BSD-3 · Apache-2.0 | REST API, 요청·응답 검증, `.env`, 문서 업로드 |
| DB | SQLAlchemy · aiomysql · greenlet | MIT | MariaDB 비동기 접속 (`app/db/`) |
| 데이터 처리 | NumPy · pandas · PyArrow · openpyxl · holidays | BSD-3 · BSD-3 · Apache-2.0 · MIT · MIT | 집계, parquet 저장, 노선 기본정보 xlsx, 한국 공휴일 |
| 수요 예측 | XGBoost | Apache-2.0 | 승객 수 예측 모델 (`scripts/train_bus.py`) |
| 배차 최적화 | Google OR-Tools (CP-SAT) | Apache-2.0 | 전 노선 운행횟수 정수계획 (`app/domains/bus/optimizer.py`) |
| 로컬 LLM · 임베딩 | PyTorch · Transformers · Accelerate · PEFT · sentence-transformers · huggingface_hub · SentencePiece · protobuf | BSD-3 · Apache-2.0 (Transformers~SentencePiece) · BSD-3 | Qwen3 실행, LoRA 어댑터, bge-m3 임베딩 |
| RAG | LangChain (core · community · huggingface · openai · text-splitters) · FAISS | MIT | 문서 나누기, 벡터 검색 |
| OpenAI (선택) | openai · tiktoken | Apache-2.0 · MIT | gpt-4o-mini 전환 시 |
| 문서 · 수집 | PyMuPDF · requests · Beautiful Soup | AGPL-3.0 · Apache-2.0 · MIT | 법령 PDF 텍스트 추출, 공개 데이터·법령 수집 스크립트 |
| 테스트 | pytest · HTTPX | MIT · BSD-3 | 자동 테스트 |
| 화면 | Vue 3 · Vite · @vitejs/plugin-vue · Naive UI · ECharts · vue-echarts · Leaflet · axios | MIT · MIT · MIT · MIT · Apache-2.0 · MIT · BSD-2 · MIT | 화면 틀, 빌드, 컴포넌트, 그래프, 지도, API 호출 |

**사전 학습 모델 · 실행 환경 · 지도**

| 이름 | 라이선스 | 어디에 |
|---|---|---|
| Qwen/Qwen3-1.7B (Hugging Face) | Apache-2.0 | 로컬 LLM (규정 답변 요약, 상담 기능 고르기) |
| BAAI/bge-m3 (Hugging Face) | MIT | 규정 문서 임베딩 |
| MariaDB 10.5 (Docker 이미지) | GPL-2.0 | 이력 DB 서버 (코드에 포함하지 않고 컨테이너로 실행) |
| Esri World Light/Dark Gray Canvas | Esri 이용약관 (출처 표기) | 배경지도 타일 |

데이터 출처(서울 열린데이터광장, 공공데이터포털 API, 법령·조례·보도자료)는 [4. 데이터](#4-데이터)에 있습니다.
