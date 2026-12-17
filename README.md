# 통합 배차 AI Agent (Dispatch AI)

> AI서비스사례연구 기말 프로젝트 · 조 **Oh!gimbak**
>
> 1차 스프린트: **버스 배차 최적화 도우미**
>
> 수요(승객 수)를 예측하고, 규정 문서(RAG)를 근거로 배차 간격·증감차를 **권고**합니다.
> AI는 보조 역할이며 **모든 권고는 `needs_review=true`** — 최종 결정은 배차 담당자가 합니다.

- **공통 아키텍처**: 수요 예측(Forecaster) · 규정 지식베이스(RAG) · 배차 권고(Advisor) + 도메인 어댑터 레지스트리
- **1차 스프린트 (구현)**: 서울 시내버스 5개 노선 (143·272·160·150·271), 2024-08-26 ~ 2026-12-06 실데이터(2년), 실측 마지막 날 + 21일 예측
- **2차 스프린트 (인터페이스만)**: 물류(화물 차량 배차) · 서비스 기사 출동 배차 → API가 `501 not_implemented` 반환

---

> **AI 코딩 도구로 작업한다면** [AGENTS.md](AGENTS.md)부터 읽게 하세요. 읽을 문서 순서, 팀 룰(커밋·브랜치·개발), 작업을 끝낼 때 할 일이 적혀 있습니다. 각자 한 작업은 [docs/worklog/](docs/worklog/README.md)에 기록합니다.

## 1. 아키텍처

```mermaid
flowchart LR
    subgraph FE["Vue 3 + Vite 패널 대시보드 (Naive UI · ECharts · Leaflet)"]
        MAP["서울 지도 노선도<br/>구간별 혼잡도·혼잡 지점"]
        CHART["24시간 실제 vs 모델 vs 베이스라인<br/>정류장 구간별 혼잡도"]
        CARD["배차 권고 패널<br/>근거·신뢰도·승인/보류"]
        QA["규정 Q&A"]
    end

    subgraph API["FastAPI  /api/{domain}/predict · ask · advise"]
        REG["DomainRegistry"]
        subgraph CORE["공통 계층 (도메인 무관)"]
            FC["Forecaster<br/>학습·평가(MAE vs 베이스라인)"]
            KB["KnowledgeBase (RAG)<br/>조항 단위 chunk · FAISS<br/>임계값 미만 → 찾을 수 없음"]
            ADV["Advisor<br/>예측 + 규정 근거<br/>confidence · needs_review"]
            LLM["LLM 선택<br/>Qwen3-1.7B(로컬) / gpt-4o-mini"]
        end
        subgraph DOM["도메인 어댑터"]
            BUS["bus ✅<br/>XGBoost · 혼잡도 · 권고 규칙"]
            LOG["logistics ⏳ 501"]
            FS["field_service ⏳ 501"]
        end
    end

    subgraph DATA["데이터"]
        SEOUL["서울 열린데이터광장<br/>OA-21219 승차 · OA-21220 운행횟수<br/>OA-21218 구간 재차인원"]
        KMA["기상청 ASOS 서울(108)"]
        BUSAPI["서울 버스노선정보 API<br/>노선 경로·정류소 좌표"]
        DOCS["docs/bus<br/>여객자동차법·시행령·시행규칙<br/>서울시 조례 · 보도자료"]
    end

    DB[("MariaDB (Docker)<br/>prediction_log · advisory_log · qa_log")]

    FE -->|/api 프록시| API
    REG --> BUS & LOG & FS
    BUS --> FC & ADV
    ADV --> KB --> LLM
    SEOUL & KMA --> FC
    BUSAPI --> MAP
    DOCS --> KB
    API --> DB
```

### 요청 흐름 — `/api/bus/advise`
1. 저장된 예측(store)에서 노선·날짜·시간의 정류장별 예상 승차를 조회
2. **승차 → 구간 재차인원 환산**: 튜닝 구간 끝(2026-09-28)까지의 구간 데이터(OA-21218, 2026-08-24부터 36일)로 만든 비율 × 예측 노선 승차
3. **혼잡도 = 버스 1대당 재차인원 ÷ 정원(55명)** → 여유 < 0.45 ≤ 보통 < 0.8 ≤ 혼잡 < 1.0 ≤ 매우혼잡
   - 시간 기준은 **버스가 기점을 출발한 시각**입니다. 원본 구간 재차인원의 "N시"가 기점을 N시대에 출발한 버스에 탄 인원이기 때문입니다.
   - 버스 1대당 재차인원 = (N시부터 3시간 예측 승차 합 × 구간 환산 비율) ÷ N시 기점 출발 횟수
   - 과거 날짜의 실제 혼잡도는 원본 구간 재차인원 ÷ 기점 출발 횟수로 바로 계산합니다 (자료가 있는 최근 8~10주)
4. 최대 혼잡 구간 기준 권고: ≥ 0.8 증차(간격 단축, 목표 혼잡도 0.7) / < 0.25 감차 검토(줄인 뒤 혼잡도 0.6 이하까지만, 최적화의 감차 조건과 같은 값) / 그 외 유지
   → 노선 기본정보의 **최소·최대 배차간격 범위 안으로 제한**, 이미 최소 간격이면 "별도 대책(구간 맞춤버스 등)"
   → 버스 대수는 전 노선 최적화와 같이 **인가대수 − 2대**(`BUS_OPT_FLEET_MARGIN`, 그날 운행시간이 길어질 때 대비) 안에서. 지금 이미 그보다 많이 쓰면 지금 대수까지
5. 권고 유형에 맞는 질문으로 **/ask와 같은 RAG 경로**를 호출해 규정 근거(문서명·조항) 첨부
6. 신뢰도(노선별 검증 오차 기반, 근거 없으면 감점) + `needs_review=true` → MariaDB 저장 → 담당자 승인/보류/반려

### 새 도메인 추가 방법 (공통 계층 수정 없음)
1. `app/domains/<name>/adapter.py`에 `DomainAdapter` 상속 클래스 작성 (`predict`, `advise`, 요청 스키마)
2. `app/domains/__init__.py`의 `register_all()`에 한 줄 등록
3. `docs/<name>/`에 규정 문서 추가 → `/api/<name>/ask` 자동 동작

---

## 2. 폴더 구조

```
ai서비스 기말과제/
├── app/                        FastAPI 백엔드
│   ├── main.py                 앱 생성·예외(501/400)·라우터 등록
│   ├── config.py               경로·모델명·임계값 (.env로 덮어쓰기)
│   ├── api/routes.py           공통 API: /api/{domain}/predict·ask·advise, 이력·검토
│   ├── core/                   ── 공통 계층 (도메인 무관) ──
│   │   ├── domain.py           DomainAdapter 인터페이스, NotImplementedDomain
│   │   ├── registry.py         도메인 레지스트리
│   │   ├── forecaster.py       Forecaster 인터페이스, MAE·개선율 계산
│   │   ├── rag.py              KnowledgeBase (문서 로드·조항 분할·FAISS·근거 기반 답변)
│   │   ├── llm.py              Qwen3(로컬) / OpenAI 선택
│   │   ├── advisor.py          권고 공통 처리 (근거·신뢰도·needs_review)
│   │   ├── agent.py            배차 상담 챗봇 (의도 분류·값 뽑기·기능 호출·숫자 검증)
│   │   ├── prompts.py          시스템 프롬프트 모음
│   │   └── schemas.py
│   ├── domains/
│   │   ├── bus/                ── 1차 스프린트 ──
│   │   │   ├── data.py         wide→long 변환, 노선정보·좌표 로드
│   │   │   ├── features.py     달력·공휴일·방학·날씨·lag 피처
│   │   │   ├── forecaster.py   XGBoost 학습·시간순 분할·배치 추론
│   │   │   ├── advisor.py      혼잡도·권고 규칙
│   │   │   ├── guide.py        길안내 (직행·환승 한 번, 구간 혼잡도·배차간격)
│   │   │   ├── calibration.py  승객 수 상한(P90) 비율표·채점
│   │   │   ├── fleet.py        도로 위 버스 대수 계산 (최적화·시뮬레이션·권고 공용)
│   │   │   ├── simulator.py    배차간격 변경 시뮬레이션
│   │   │   ├── optimizer.py    전 노선 배차 최적화 (OR-Tools CP-SAT, 비교용 그리디)
│   │   │   ├── backtest.py     배차 방식 성능 비교 채점 (현행·규칙·그리디·최적화)
│   │   │   ├── schemas.py      버스 요청·응답 스키마
│   │   │   └── adapter.py      버스 어댑터 + 지도용 API
│   │   ├── logistics/          인터페이스·스키마만 (501)
│   │   └── field_service/      인터페이스·스키마만 (501)
│   └── db/                     SQLAlchemy async 모델·저장소
├── scripts/                    데이터 수집·학습·인덱싱 CLI
├── frontend/                   Vue 3 + Vite 패널 대시보드
│   └── src/                    layout.js(패널 배치) · theme.js(주간/야간) · components/
├── docs/bus/                   RAG 규정 문서 (PDF·TXT)
├── eval/                       RAG 평가 문항과 결과 (LLM 튜닝)
├── docker/                     MariaDB (교수님 maria_db.yml 템플릿 기반)
├── tests/                      pytest (합성 데이터)
└── data/ models/ vectorstore/ hf_models/   ← 생성물, 커밋 제외 (스냅샷은 3-3 참고)
```

---

## 3. 실행 방법

### 3-0. 사전 준비
| 항목 | 비고 |
|---|---|
| Python 3.11 또는 3.12 | 교수님 가이드 기준은 3.11. Windows에서는 3.12로 검증 |
| Node.js 20+ | 프론트엔드 |
| Docker Desktop | MariaDB |
| `brew install libomp` | macOS에서 XGBoost 실행에 필요 |
| (선택) 공공데이터포털 인증키 | 실데이터 날씨·노선 좌표 수집 시 |

### 3-1. 설치
**스크립트로 한 번에** (가상환경 → 패키지 → 프론트 패키지 → `.env` → 데이터·모델 확인 → 길안내용 전체 노선). 여러 번 실행해도 됩니다. `.env`에 `DATA_GO_KR_API_KEY`가 있으면 길안내용 전체 노선 정류장까지 받습니다(처음 약 5분).
```bash
bash scripts/setup.sh        # macOS
.\scripts\setup.ps1         # Windows PowerShell
```
PowerShell이 스크립트 실행을 막으면 `powershell -ExecutionPolicy Bypass -File scripts\setup.ps1`로 실행합니다.

**직접 설치** (macOS 기준. Windows는 `py -3.11 -m venv .venv` → `.venv\Scripts\Activate`)
```bash
cd "ai서비스 기말과제"
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # 키 입력 (OpenAI는 선택)
cd frontend && npm install && cd ..
```

**발표용 환경을 그대로 재현하려면** — `requirements.txt`에는 버전이 없어 설치한 날에 따라 패키지 버전이 달라집니다. 2026-11-22에 테스트가 통과한 Windows·CUDA 12.4 환경의 버전을 `requirements.lock.windows-cu124.txt`에 남겼습니다. macOS(Apple Silicon)는 2026-11-24에 테스트가 통과한 환경의 버전을 `requirements.lock.macos.txt`에 남겼습니다.
```powershell
pip install -r requirements.lock.windows-cu124.txt --extra-index-url https://download.pytorch.org/whl/cu124
```
```bash
python3.11 -m venv .venv && .venv/bin/pip install -r requirements.lock.macos.txt    # macOS
```

### 3-2. 빠른 실행 — 합성 데이터만으로 (실데이터·API 키 없이)
```bash
python scripts/make_sample_data.py           # data/sample 생성 (실데이터와 같은 스키마 + 가상 노선 좌표, 60주)
python scripts/train_bus.py --mode sample    # 학습 → 모델/베이스라인 MAE·개선율 출력
python scripts/calibrate_p90.py --mode sample  # 승객 수 상한 비율표 (배차 최적화에 필요)
python scripts/build_index.py                # 규정 문서 FAISS 인덱스 (bge-m3 최초 1회 다운로드 ~2.3GB)
```
`.env`에서 `DATA_MODE=sample`로 바꾼 뒤 아래 3-4로 서버를 띄웁니다. (실데이터가 없으면 `auto`도 sample로 동작)

### 3-3. 실데이터로 실행
**빠른 방법**: [Release `data-snapshot-20261217`](https://github.com/hyeonmi999/dispatch-ai/releases/tag/data-snapshot-20261217)에 데이터·모델·FAISS 인덱스 스냅샷이 있습니다 (실측 ~12-06, 예측 ~12-27, 날씨 ~12-16, 운행시간 표 포함). 그 전 묶음 `data-snapshot-20261210`은 실측 ~11-29, `data-snapshot-20261113`은 실측 ~11-01입니다. 혼잡도 계산을 기점 출발 시각 기준으로 고치기 전의 코드에는 이 묶음이 맞지 않으니, 그 코드에는 `data-snapshot-20261107`을 쓰세요(섞어 쓰면 오류 없이 혼잡도만 틀립니다). 프로젝트 루트에서 압축을 풀면 아래 수집·학습 없이 3-4로 넘어갈 수 있습니다. LLM·임베딩 모델(`hf_models/`)은 포함되지 않아 처음 쓸 때 내려받습니다.
```bash
tar -xzf dispatch-ai-data.tar.gz
tar -xzf dispatch-ai-models.tar.gz
tar -xzf dispatch-ai-vectorstore.tar.gz
```

**직접 수집·학습**
1. **노선 기본정보 엑셀(수동)**: [서울 열린데이터광장](https://data.seoul.go.kr)에서 「서울시 버스노선 기본정보」, 「서울시 버스노선 ID 정보」를 받아 `data/raw/`에 저장
   - `서울시버스노선기본정보(20260902).xlsx`, `서울시버스노선ID정보(20260902).xlsx`
2. 나머지는 스크립트가 받습니다.
```bash
python scripts/download_seoul_bus.py         # OA-21219·21220 최근 1년치 + OA-21218 2026-09 이후, 노선 필터링 후 원본 삭제 (~1.5GB 다운로드 → 18MB)
# 과거 1년치 (작년 같은 주 피처용) → data/interim/*_history.parquet
python scripts/download_seoul_bus.py --datasets OA-21219 OA-21220 \
    --seqs 2408 2409 2410 2411 2412 2501 2502 2503 2504 2505 2506 2507 2508 2509 \
    --min-date 20240826 --max-date 20250928 --suffix _history
python scripts/fetch_weather.py --start 2024-08-01   # 기상청 ASOS 서울 시간자료 (DATA_GO_KR_API_KEY 필요)
python scripts/fetch_route_geo.py            # 노선 경로·정류소 좌표 (DATA_GO_KR_API_KEY 필요)
python scripts/train_bus.py --mode real      # 약 7분 (M 시리즈, 2년치 844만 행)
python scripts/calibrate_p90.py              # 승객 수 상한 비율표 → models/bus/real/p90.json (배차 최적화에 필요)
bash scripts/build_runtime_table.sh          # (선택) 시간대별 한 바퀴 운행시간 표 (OA-21217, ~0.8GB 다운로드 → 3MB) → data/interim/runtime_table.parquet. 없으면 고정 운행시간
python scripts/backtest.py                   # (선택) 배차 방식 성능 비교 → eval/results/backtest.json, 약 30초
python scripts/build_index.py
```

### 3-3-1. (선택) 길안내를 서울 버스 전체 노선으로
길안내(F-28)는 기본으로 이 서비스가 예측하는 5개 노선만 압니다. 아래 스크립트로 전체 노선의 정류장 목록을 받아 두면 서울 버스 723개 노선에서 경로를 찾습니다. `.env`의 `DATA_GO_KR_API_KEY`(공공데이터포털 「서울특별시_버스노선정보조회」)가 필요하고, 노선마다 한 번씩 약 720번 호출해 5분쯤 걸립니다. 중간에 끊겨도 다시 실행하면 이어서 받습니다. 탑승 시간 계산에 쓰는 정류장별 시간표와 도로 거리도 함께 받습니다.
```bash
python scripts/fetch_network_stops.py        # → data/interim/network/stops.parquet, routes.parquet (커밋 제외)
```
받은 뒤 서버를 다시 띄우면 적용됩니다. 혼잡도는 여전히 5개 노선에만 나오고, 나머지 노선은 배차간격·대략의 시간만 안내합니다.

### 3-3-2. (선택) 관제 화면의 실시간 돌발·정체 (TOPIS)
관제 탭의 "실시간 돌발·정체" 패널은 서울 TOPIS의 실시간 사고·공사·행사와 도로 소통으로 "143번 경로에 사고", "평소보다 한 바퀴 약 N분 더"(평소 한 바퀴의 15% 이상일 때), "인가대수 부족 가능"을 알립니다. 같은 값으로 **노선 지도**에도 노선 선 아래 **도로 교통** 띠(평소 같은 시간 대비 속도: 노랑 85% 아래 · 주황 ⅔ 아래 · 빨강 절반 아래, 평소대로면 띠 없음)와 돌발 표식이 나옵니다. 지도 오른쪽 위 "실시간 표시"에서 끄고 켭니다. **배차는 바꾸지 않습니다.** 받은 실시간 값은 기록으로 남아 나중에 "기록 다시 보기"로 같은 화면을 다시 볼 수 있습니다(시연용).

**키가 없어도 됩니다.** 무엇이 되는지는 갖춘 파일에 따라 다릅니다.

| 갖춘 것 | 실시간 | 기록 다시 보기 | 사고 표시 | 한 바퀴 추가 시간·인가대수 경고 | 지도 도로 교통 띠 |
|---|---|---|---|---|---|
| 아무것도 없음 | ✕ (패널에 "키가 필요합니다" 안내) | ✕ ("받아 둔 기록이 없습니다") | ✕ | ✕ | ✕ |
| 팀 공유 묶음만 풀기 (키 없음) | ✕ | ✅ 묶음에 든 기록 | ✅ | ✅ | ✅ |
| 묶음 + `.env`에 `SEOUL_OPEN_API_KEY` | ✅ (받을 때마다 기록도 남음) | ✅ | ✅ | ✅ | ✅ |
| 키만 있고 묶음 없음 | ✅ 사고만 | ✅ | ✅ | ✕ → 아래 두 스크립트 실행 | ✕ → 같음 |
| 예전 묶음(11/28 오후, 구간 표 없음) | 묶음대로 | 묶음대로 | ✅ | ✅ | ✕ → 새 묶음을 받거나 키로 `build_topis_links.sh` |

**키가 없는 PC (팀원)**: [Release `topis-data-20261128`](https://github.com/hyeonmi999/dispatch-ai/releases/tag/topis-data-20261128)의 묶음 `dispatch-ai-topis-20261128.tar.gz`를 받아 프로젝트 루트에서 풀고 서버를 다시 띄웁니다.
```bash
tar -xzf dispatch-ai-topis-20261128.tar.gz   # → data/interim/topis/ (평소 속도·링크 대응표·구간 표·기록)
```
관제 탭 패널에서 **기록 다시 보기**를 누르면 됩니다. 화면에 "기록 시각 — 지금 상황 아님"이 함께 나옵니다. 평소 속도 표만 새로 만들고 싶으면 키 없이 `bash scripts/build_topis_speed.sh`(TOPIS 자료실 월별 파일, 달마다 약 35MB)를 실행해도 됩니다.

**키가 있는 PC**: 서울 열린데이터광장(data.seoul.go.kr) → 이용 안내 → Open API 소개 → **「인증키 신청 - 일반」**으로 받은 키를 `.env`의 `SEOUL_OPEN_API_KEY`에 넣습니다(공공데이터포털 키와 다른 키, 데이터셋별 신청 없음).
```bash
bash scripts/build_topis_speed.sh     # 평소 링크 속도 (키 없음, 약 30초) → data/interim/topis/link_speed.parquet
bash scripts/build_topis_links.sh     # 노선 ↔ 링크 대응표 + 링크 ↔ 정류장 구간 표 (키 필요, 링크 5,075개 약 1분) → route_links.parquet, route_link_segments.parquet
bash scripts/build_topis_links.sh --segments-only   # (키 없이) 받아 둔 꼭짓점으로 구간 표만 다시 만듦 (노선 좌표가 바뀌었을 때)
bash scripts/record_topis.sh --every 5 --minutes 60   # (선택) 서버 없이 시연용 기록 모으기
tar -czf dispatch-ai-topis-$(date +%Y%m%d).tar.gz data/interim/topis/link_speed.parquet data/interim/topis/links.parquet \
    data/interim/topis/route_links.parquet data/interim/topis/route_link_segments.parquet data/interim/topis/route_links_summary.json \
    data/interim/topis/snapshots   # 팀 공유 묶음 (키 없음)
```
Windows는 같은 이름의 `.ps1`을 씁니다. 기록·묶음에는 키가 들어가지 않습니다.

### 3-4. 서버 실행
**스크립트로 한 번에** (MariaDB → API 서버 8000 → 화면 5173). 같은 포트를 쓰는 이전 서버가 있으면 알려 주고 멈춥니다.
```bash
bash scripts/run.sh          # macOS (Ctrl+C로 함께 종료)
.\scripts\run.ps1           # Windows PowerShell (API 서버는 새 창)
```

**직접 실행**
```bash
# MariaDB (Docker Desktop 실행 후)
cp docker/.env.example docker/.env
docker compose -p dispatch_ai -f docker/maria_db.yml up -d

# 백엔드 (프로젝트 루트)
python -m uvicorn app.main:app --port 8000      # API 문서: http://localhost:8000/docs

# 프론트엔드 (새 터미널)
cd frontend && npm run dev                      # http://localhost:5173
```
- DB가 꺼져 있어도 API는 동작하고 응답에 `"db_saved": false`가 붙습니다.
- **보안 주의**: `docker/maria_db.yml`은 3379 포트를 내 PC(`127.0.0.1`)에만 엽니다. `.env.example`의 DB 비밀번호는 공개된 예시 값이므로 포트를 외부에 열지 마세요.
- 로컬 LLM은 팀 공통 Qwen3-1.7B(~4GB)이고 첫 질문 때 로드됩니다. 발표·평가 숫자는 모두 이 모델 기준입니다. Apple Silicon MPS에서 답변 약 5~10초.
- LLM을 `openai`로 고르면 `.env`의 `OPENAI_API_KEY`가 필요합니다. 없으면 400과 함께 안내 문구를 반환합니다.

### 3-5. 테스트
```bash
python -m pytest -q      # 합성 데이터 기준: 시간순 분할·lag 누수·지표·운행횟수 선택·상한 비율·시뮬레이션·배차 최적화·성능 비교·API 계약·501·OpenAI 키 오류·챗봇(의도 분류·값 뽑기·숫자 검증·LLM 문장 검증)·길안내·노선 정보·문서 관리
```

---

## 4. 데이터

| 데이터 | 출처 | 사용 |
|---|---|---|
| OA-21219 정류장별 승차 승객수 (1일 1시간) | 서울 열린데이터광장 | **예측 대상 y** |
| OA-21220 정류장별 운행횟수 (1일 1시간) | 〃 | 피처(배차 계획) · 혼잡도 분모(앞쪽 정류장 5곳의 값 = 기점 출발 횟수) |
| OA-21218 구간별 재차인원 (1일 1시간) | 〃 (2026-08-24 ~) | 승차 → 구간 재차인원 환산 비율 |
| 버스노선 기본정보 · 노선ID | 〃 (엑셀) | 기준 배차간격, 최소·최대 배차, 인가대수, 운행시간 |
| OA-21217 구간별 평균 운행시간 (1일 1시간) | 〃 (2026-05 ~) | 기점 출발 시각별 한 바퀴 운행시간 → 도로 위 버스 대수(최적화·시뮬레이션·권고). 날짜 D에는 D − 21일까지의 최근 8주 중앙값 (이슈 #42) |
| 기상청 ASOS 서울(108) 시간자료 | 공공데이터포털 API | 기온·강수·습도 피처 |
| 버스노선정보조회 (노선 경로·정류소) | 공공데이터포털 API (`ws.bus.go.kr`) | 지도 |
| 한국 공휴일 | `holidays` 패키지 | 공휴일·연휴 전날 피처 |

- **OA-12913**(월 단위 합계): 시간대 정보가 없어 학습에 사용하지 않음 (보조 확인용)
- **OA-21217**(구간 운행시간): 한때 2025년 12월 이후 갱신이 멈췄으나 다시 공개돼 사용 (2026-12-17 갱신 때 2026-12-06까지 받음). "N시"는 그 구간을 지난 시각이라 버스를 따라가며 구간 시간을 더함 (`app/domains/bus/runtime.py`)
- **원천 결측일**: 승차 18일, 운행 24일이 원천 파일에 없음 (예: 2025-11-28 ~ 12-04) → 0이 아닌 결측으로 처리
- **원천 이상일 (행은 있지만 값이 비정상)** — 원 규칙(빈칸 = 0명)을 그대로 쓰면 "하루 승객 0명"으로 학습·평가되므로 자동 탐지해 결측 처리
  (`BusDataset.find_anomalies`, 화면에 "실측 제외" 안내)

  | 날짜 | 상태 | 판정 |
  |---|---|---|
  | 2026-09-29, 10-01 | 버스는 평소처럼 운행, 승차 값만 24시간 전부 빈칸 | 승차 집계 누락 |
  | 2026-01-13 ~ 14 | 운행횟수·승차 모두 평소의 10~20% 미만 | 운행 중단(파업 추정) |
  | 2026-05-18 | 운행횟수 값만 전부 빈칸 | 운행 집계 누락 |
- **공공데이터포털에서 신청한 서비스**: 서울특별시_버스노선정보조회, 서울특별시_버스위치정보조회(2차 스프린트 실시간용), 서울특별시_정류소정보조회, 기상청_지상(종관, ASOS) 시간자료 조회서비스

### RAG 문서 수집 (`docs/bus/`)
| 문서 | 받는 곳 |
|---|---|
| 여객자동차 운수사업법 · 시행령 · 시행규칙 | [국가법령정보센터](https://www.law.go.kr) → 법령 검색 → 저장(PDF) |
| 서울특별시 시내버스 준공영제 운영 조례, 재정지원 및 안전 운행기준 조례, 정류소 정비·관리 조례, 용산구 버스노선조정위원회 조례 | [자치법규정보시스템](https://www.elis.go.kr) → PDF |
| 서울시 교통 보도자료 8건 (다람쥐버스, 혼잡도 안내, 노선 조정, 집중배차 등) | `python scripts/fetch_press_docs.py` (교통분야 누리집·내 손안에 서울) |

- PDF는 텍스트 추출이 가능한 파일이어야 합니다 (스캔 이미지 X). 파일명이 답변의 **출처 문서명**으로 표시됩니다.
- 법령 PDF는 목차와 부칙을 제외하고 **조항(제N조) 단위**로 나눠 인덱싱합니다. `docs/`가 바뀌면 다음 질의 때 인덱스를 자동 재생성합니다.
- 서울시의 배차간격·증차 "내부 지침" 원문은 공개본이 없어, 권고 근거는 법령(사업계획 변경 기준)과 정책 사례(보도자료)로 제시합니다.

---

## 5. 수요 예측 모델

- **y**: 노선·정류장·시간대별 승차 승객 수
- **X**: 노선·정류장(범주형), 정류장 순서, 시간, 요일, 주말, 공휴일, 연휴 전날, 방학, 기온·강수·습도, 운행횟수(배차 계획),
  **3~6주 전(21·28·35·42일 전) 같은 요일·시간 승객 수와 평균**, **작년 같은 주(357·364·371일 전)와 평균, 작년 그날의 공휴일 여부**
- **모델**: XGBoost 단독 (`hist`, 범주형 직접 처리, early stopping), 학습 2년치(2024-10 ~ 2026-08)
- **베이스라인**: 작년 같은 요일·같은 시간대 승객 수 (21일 앞 예측에서도 항상 알 수 있는 값)

### 왜 "21일 앞" 예측인가 — 데이터 공개 시차
서울시 승객 데이터(OA-21219)는 **주 단위로, 주가 끝나고 8일 뒤 월요일에 공개**됩니다 (예: 10/12~18 주 → 10/26 공개).
그래서 어느 날이든 가장 최근 실측이 8~14일 전입니다. 처음 버전처럼 "1주 전 같은 요일" 값을 입력으로 쓰면
실측 마지막 날 + 7일까지만 예측돼 **오늘을 예측할 수 없었습니다.**
입력을 모두 21일 이상 과거 값으로 바꿔 **실측 마지막 날 + 21일**(현재 12/06 → 12/27)까지 예측합니다.
새 주 데이터가 공개될 때 다운로드·재학습하면 예측 구간도 1주씩 앞으로 이동합니다. (아래 '데이터 갱신' 참고)

### 설정 비교 실험 (10/18까지 데이터 기준, 같은 검증 행 48만 건, 원천 이상일 제외)
| 설정 | 정류장·시간 MAE | 노선·시간 MAE | 추석 주간 노선·시간 |
|---|---|---|---|
| 베이스라인: 전주 같은 요일 *(공개 시차로 실제 운영 불가)* | 6.02명 | 220명 | 544명 |
| 베이스라인: 작년 같은 요일 | 6.02명 | 208명 | 541명 |
| (이전) 1~4주 전 lag, 학습 1년, 7일 앞 | 3.94명 | 93명 | – |
| A 3~6주 전만, 학습 1년 | 4.01명 | 100명 | 186명 |
| B 3~6주 전 + 작년 같은 주, 학습 1년 | 3.98명 | 93명 | 190명 |
| C 작년 같은 주만, 학습 1년 *(장기 예측 후보)* | 4.03명 | 91명 | 203명 |
| D 3~6주 전만, 학습 2년 | 3.93명 | 92명 | 163명 |
| **E 3~6주 전 + 작년 같은 주, 학습 2년 ← 채택** | **3.91명** | **85명** | **157명** |

- 예측 거리만 바꿨을 때(정제 데이터): 7일 3.94 → 14일 3.97 → 21일 3.98 → 28일 4.00명 — 21일 앞으로 늘려도 손실 1% 수준
- 최근 자료가 "지금 수준"(중요도 0.68), 작년 자료가 계절·연휴 패턴을 보정하고, 학습 2년이 추석을 두 번 보게 해 연휴 오차를 크게 줄였습니다.
- 추석 당일처럼 1년에 한 번 오는 날은 여전히 과대 예측(143번 9/25 하루 실제 1.76만 명, 예측 2.49만 명)하는 한계가 있습니다.

### 시간 순서 분할 (무작위 분할 없음)
| 구간 | 기간 | 용도 |
|---|---|---|
| train | 2024-10-07 ~ 2026-08-17 | 학습 (최근 lag 42일이 생기는 날부터) |
| early stop | 2026-08-18 ~ 2026-08-31 | 트리 수 결정 (검증 구간은 보지 않음). 상한 10,000개 중 2,797개에서 멈춤 |
| **valid** | **2026-09-01 ~ 2026-12-06** | 최종 평가 (추석 연휴 포함) |
| forecast | 2026-12-07 ~ 2026-12-27 | 향후 21일 예측 (요일유형이 같은 가장 최근 날의 운행횟수를 배차 계획으로 가정) |

- 누수 방지: 모든 lag는 21일 이상 과거 값(테스트로 검증), 학습 코드에서 `train.max < early.min ≤ early.max < valid.min`을 assert
- 미래 날씨: 12/08까지는 ASOS 관측(2026-12-10 갱신 기준), 그 이후는 작년 같은 시기(±3일) 시간대 평균 (기상청 단기·중기예보 API를 신청하면 예보로 교체 가능)

### 데이터 갱신 (주 1회)
주간 파일은 매주 월요일 공개됩니다. seq는 공개일(YYMMDD)이며, 받은 뒤 서버를 재시작합니다. 최근 몇 주만 주간 파일로 남고 지난 달 것은 월간 묶음(YYMM)으로 합쳐지므로, 목록(`scripts/download_seoul_bus.py`의 `MONTHLY_SEQS`·`WEEKLY_SEQS`)이 "잘못된 접근"으로 실패하면 서울 열린데이터광장 파일 목록에 맞춰 고칩니다.
모델 학습 구간은 2026-08-17까지로 고정되어 있어, 새 데이터는 lag 입력을 통해 반영됩니다.
승차 → 구간 재차인원 환산 비율은 튜닝 구간 끝(2026-09-28)까지의 자료로만 만듭니다. 평가 구간의 실제 재차인원이 섞이면 배차 방식 성능 비교 점수가 부풀려지기 때문입니다.
```bash
python scripts/download_seoul_bus.py --seqs 261214 --append   # 11/30~12/06 주 → boarding·dispatch·section에 추가
python scripts/download_seoul_bus.py --datasets OA-21217 --seqs 261214 --append   # 운행시간 (그다음 build_runtime_table)
python scripts/check_drift.py                # 재학습 **전에**: 3주 전에 만든 예측과 새 실측 비교 → eval/results/drift/
python scripts/fetch_weather.py --start 2024-08-01
python scripts/train_bus.py --mode real      # 환산 비율만 다시 만들 때는 --profile-only (수 초)
                                             # 학습 전 지금 모델을 models/bus/real/previous/로 보존, 끝나면 같은 행으로 비교
                                             # → eval/results/model_compare_<새 버전>.json. 나빠졌으면 --rollback (한 번 더 하면 원래대로)
python scripts/calibrate_p90.py              # 재학습하면 상한 비율표도 다시 만듦
python scripts/backtest.py                   # 배차 방식 성능 비교도 다시 채점
```

### 검증 결과 (실데이터, `models/bus/real/metrics.json`)
| 단위 | 모델 MAE | 베이스라인(작년 같은 요일) | 개선율 |
|---|---|---|---|
| 단위 | 모델 MAE | 베이스라인(작년 같은 요일) | 개선율 | 모델 WAPE | 베이스라인 WAPE |
|---|---|---|---|---|---|
| 정류장·시간대 (n=940,885) | **3.88명** | 5.72명 | **32.1%** | 26.6% | 39.2% |
| 노선 전체·시간대 합계 (n=9,659) | **78.3명** | 155.1명 | **49.5%** | **5.5%** | 10.9% |
| 평일 / 토요일 / 일·공휴일 (정류장·시간) | 4.02 / 4.02 / 3.39명 | 5.76 / 5.62 / 5.66명 | 30.2 / 28.5 / 40.0% | | |

참고: 같은 행에서 "전주 같은 요일" 값의 MAE는 5.64명(정류장·시간) / 164명(노선·시간)입니다. WAPE = 오차 합 ÷ 실제 합 (2026-12-04 추가).

예측 저장소의 검증 구간 행 가운데 작년 값이 있는 행(965,022개, 위 표보다 "전주 값" 조건이 없어 조금 많음. 작년 값이 없는 11/27~12/03은 빠짐)으로 추석 앞뒤를 나누면

| 단위 | 모델 WAPE | 베이스라인 WAPE | MAE 개선율 |
|---|---|---|---|
| 정류장·시간대 | 26.6% | 39.8% | 33.2% |
| 노선·시간대 합계 | **5.5%** | 11.9% | 54.0% |
| ┗ 추석 앞뒤 9/22~10/12 | 7.5% | 31.3% | 76.0% |
| ┗ 그 밖의 날 | 5.0% | 7.2% | **30.8%** |

노선·시간 개선율이 큰 것은 대부분 추석 날짜 차이(작년 10/06, 올해 9/25) 때문입니다. 추석 앞뒤를 빼면 개선율은 30.8%, 모델 WAPE는 5.0%입니다.

**배차 담당자의 말로**: 가장 붐비는 구간에서 버스 한 대에 탄 사람 수를 평균 4명 차이로 맞히고, 다섯 시간대 중 한 곳은 혼잡 단계를 한 칸 다르게 말합니다. 그래서 전 노선 배차 최적화는 평균이 아니라 상한(P90)으로 증차를 판단합니다. 노선별 배차 권고(권고 카드·챗봇)는 평균 예측 기준입니다 → [docs/guides/prediction-error.md](docs/guides/prediction-error.md)

2026-11-13 재학습: 트리 수 상한을 2,000 → 10,000으로 올리고(2,797에서 멈춤) 10/26~11/01 주를 검증 구간에 더했습니다.
같은 검증 구간(~10/25)으로 비교하면 노선·시간 MAE는 81.9 → 81.3명으로, 상한을 올린 효과는 1% 미만입니다.

2026-12-10 재학습 (데이터 갱신): 11/02~11/29 4주를 검증 구간에 더했습니다. 학습 구간은 그대로라 트리 수(2,797)와 가중치가 같고,
직전 모델과 새로 들어온 날짜의 정류장·시간 MAE도 3.829명으로 같습니다 (`eval/results/model_compare_xgb-bus-real-202612100008.json`).
재학습 전 오차 점검(`eval/results/drift/forward_*`)은 11/02~11/22 세 주 모두 정상(평가 기준 MAE 대비 ×1.05~1.07)이었습니다.

2026-12-17 재학습 (데이터 갱신): 11/30~12/06 한 주를 검증 구간에 더했습니다 (서울시가 12/14에 공개한 마지막 주. 다음 주는 12/21 공개라 제출 전에는 이것이 마지막). 학습 구간은 그대로라 트리 수(2,797)가 같고,
직전 모델과 새로 들어온 날짜의 정류장·시간 MAE도 3.745명으로 같습니다 (`eval/results/model_compare_xgb-bus-real-202612171529.json`).
재학습 전 오차 점검은 11/30~12/06 주도 정상(×1.006, 상한 적중 94.2%)이라, 지금까지 점검한 실제 9주(다시 돌려 본 5주 + 새로 들어온 4주)가 모두 기준(1.2배) 안입니다.

**이 수치를 읽을 때 주의할 점**
- 개선율 50%는 추석 영향이 큽니다. 2025년 추석(10/6)과 2026년 추석(9/25)의 날짜가 달라 '작년 같은 요일' 값이 크게 빗나가는 3주가 포함돼 있습니다.

| 주 (노선·시간 MAE) | 모델 | 작년 같은 요일 |
|---|---|---|
| 9/7~13 | 66.4명 | 90.4명 |
| 9/21~27 (추석) | 131.9명 | 407.5명 |
| 10/5~11 (작년 추석) | 72.7명 | 487.5명 |
| 10/19~25 | 66.2명 | 87.4명 |
| 10/26~11/1 | 71.5명 | 99.5명 |
| 11/2~8 | 68.0명 | 93.5명 |
| 11/9~15 | 62.9명 | 100.8명 |
| 11/16~22 | 83.2명 | 104.3명 |
| 11/23~26 | 79.6명 | 101.6명 |

- 추석 영향이 없는 주의 개선 폭은 20~44%이며, 연휴 전후에 모델의 강점이 큽니다.
- 검증은 실제 운행횟수를 입력으로 씁니다. 실제 예측에서는 운행횟수를 모르므로 '요일유형이 같은 가장 최근 값'으로 가정하며, 그만큼 오차가 조금 큽니다.

**실제 예측 검증 (재학습 전 모델, 2026-10-19 ~ 25)** — 10/18까지의 데이터로 미리 만들어 둔 예측을 나중에 공개된 실측과 비교했습니다. (같은 76,719행)

| 단위 | 실제 예측 | 검증 방식(실제 운행횟수 사용) | 작년 같은 요일 |
|---|---|---|---|
| 정류장·시간대 | **4.09명** | 3.90명 | 5.43명 |
| 노선 전체·시간대 합계 | **75.2명** | 67.1명 | 87.5명 |

일별 승객 합계 오차는 -3.3 ~ +3.3%, 주간 합계는 +1.05%입니다.

### 단기 모델 실험과 운행횟수 입력 (`scripts/experiment_short_lag.py`)
공개 시차 때문에 오늘 예측에 쓸 수 있는 가장 최근 값은 2주 전입니다. 단기 구간만 2주 전 값을 쓰는 모델을 따로 둘지 같은 53만 행, 시드 2개로 비교했습니다.
값은 노선·시간대 합계 MAE이며, 오늘을 예측하는 상황(실측 끝 + 8~14일)을 흉내 냈습니다. 날씨는 관측값을 썼습니다.

| 상황 | E 3~6주 전 (현재) | F 2~5주 전 |
|---|---|---|
| 전체, 요일유형 맞춘 운행횟수 | 97.4~97.7명 | 98.0~98.2명 |
| 전체, 실제 운행횟수 | 83.2~83.7명 | 83.0~83.2명 |
| 일반일 | 83.1~83.3명 | 83.1~83.5명 |
| 변화 직후 (2주 전과 3주 전 10% 이상 차이, 8일) | 109.2명 | 108.4~109.1명 |

→ 차이가 시드 차이 수준이라 **모델을 나누지 않고 하나로 유지**합니다.

같은 실험에서 운행횟수 입력이 더 큰 영향을 준다는 점을 확인해, 예측 때 고르는 방식을 바꿨습니다.

| 운행횟수 입력 (모델 E) | 노선·시간 MAE | 정류장·시간 MAE |
|---|---|---|
| 최근 같은 요일 값, 휴일 여부 무시 (이전) | 132.3명 | 4.30명 |
| **요일유형이 같은 가장 최근 값 (현재)** | **97.4명** | **4.13명** |
| 실제 운행횟수 (평가 전용, 미래에는 알 수 없음) | 83.2명 | 3.90명 |

평가 구간에 추석과 대체 휴일이 몰려 있어 평상시 개선 폭은 이보다 작습니다. 일반일은 고르는 날이 같아 결과도 같습니다.
위 '검증 결과' 표는 실제 운행횟수를 넣은 값이므로, 운영 성능은 바로 위 표의 '현재' 줄에 가깝습니다.

> 합성 데이터 결과(참고, 60주 생성): 정류장·시간대 MAE 2.88 vs 5.11명 (개선 43.6%)

---

## 6. API

| 메서드 | 경로 | 설명 |
|---|---|---|
| GET | `/api/health` | 서버 상태 (DB 연결, LLM, 도메인 목록) |
| GET | `/api/domains` | 등록 도메인·상태 |
| GET | `/api/{domain}/schema` | 도메인별 요청 스키마 |
| POST | `/api/{domain}/predict` | 수요 예측 `{"route":"143","date":"2026-10-13","hour":8}` |
| POST | `/api/{domain}/ask` | 규정 질의응답 `{"question":"…","llm":"qwen","embedding":"bge"}` → 답변 + 출처(문서명·조항·쪽) / 근거 없으면 `found:false`, "찾을 수 없음" |
| POST | `/api/{domain}/advise` | 배차 권고 `{"route":"143","date":"2026-10-13","hour":7,"use_llm":true}` → 예상 승객·혼잡도·권고 간격·추가 차량·근거·신뢰도·`needs_review` |
| POST | `/api/{domain}/chat` | 배차 상담 챗봇 `{"message":"160번 10월 28일 오후 3시에 혼잡해?","history":[]}` → 질문 속 단어로 기능(예측·권고·규정·길안내·노선 정보)을 골라 부르고 답변 + 부른 기능(`tools`) + 근거(`sources`) + 숫자 검증 결과(`numbers_verified`) + `needs_review`. 빠진 값은 되묻고(`intent: clarify`), 버스와 무관한 질문은 기능을 부르지 않음. 형식은 `docs/contracts.md` |
| POST | `/api/bus/guide` | 버스 길안내 `{"origin":"정릉우체국앞","destination":"종로3가역","date":"2026-10-25","hour":8}` (출발 정류장 대신 `lat`·`lng`로 현재 위치를 줄 수 있음) → 직행·환승 한 번 경로, 경로별 탈 구간의 예상 혼잡도·배차간격·대략의 소요 시간, 추천 경로. 전체 노선 정류장 파일이 있으면 서울 버스 전체에서 찾고(혼잡도는 예측하는 5개 노선만), 없으면 5개 노선만 안내 |
| GET | `/api/bus/stops/search?q=` | 정류장 이름 검색 (이름·좌표·지나는 노선) |
| GET | `/api/bus/routes/{route}/info` | 노선 기본 정보: 기점·종점, 첫차·막차, 배차간격, 한 바퀴 운행시간, 인가대수, 주요 정류장 |
| POST | `/api/bus/advise/all` | 선택 시간대 **전체 노선** 권고 `{"date":"2026-10-28","hour":8}` → 증차 필요 → 별도 대책 → 감차 검토 → 유지 순 (규정 근거는 권고 유형별 1회 조회) |
| POST | `/api/bus/simulate` | 배차간격 변경 시뮬레이션 `{"route":"143","date":"2026-10-28","hour":8,"interval":5}` → 지금과 바꾼 뒤의 최대 혼잡도·구간별 혼잡도·필요한 버스 대수와 인가대수 초과 여부(`fleet`)·`needs_review`. 승객 수는 그대로라고 가정. 간격이 노선의 최소~최대 배차간격 밖이면 400 |
| POST | `/api/bus/optimize` | 전 노선 배차 최적화 `{"date":"2026-10-28","hours":[6,7,8,9]}` → 노선·시간별 현행·권고 운행횟수와 증차·감차·유지 구분, 필요 버스 대수, 전후 혼잡도, 더 늘리지 못한 이유(`binding`), `needs_review`. 기본은 붐비는 곳은 늘리고 한가한 곳은 줄이는 설정(감차 권고에는 `cut_notice` 안내)이며, `weights.change`를 1 이상으로 주면 늘리기만 함. 승객 수 상한(P90) 기준으로 판단하며 `python scripts/calibrate_p90.py`를 먼저 실행해야 함 (없으면 503) |
| GET | `/api/bus/traffic/alerts?mode=live\|replay` | 실시간 사고·정체 알림 (TOPIS). 노선별 경로 위 돌발·한 바퀴 추가 시간·인가대수 부족 가능, `needs_review`. 키가 없으면 실시간 503, 기록 다시 보기는 됨 (3-3-2) |
| GET | `/api/bus/traffic/snapshots` | 받아 둔 실시간 기록 목록 |
| GET | `/api/advisories/batches` | 권고 이력 — 시간대별 "전체 노선 권고" 묶음 (권고 유형별 건수, 검토 진행) |
| GET | `/api/advisories/batches/{id}` | 묶음 1건의 노선별 저장된 권고 (현재 검토 상태 반영) |
| GET | `/api/advisories` | 개별 권고 이력 (MariaDB) |
| GET | `/api/advisories/{id}` | 저장된 권고 1건 (생성 당시 응답 전체 + 검토 상태) |
| POST | `/api/advisories/{id}/review` | 담당자 검토 `{"status":"approved|held|rejected"}`. 한 건에 한 번 (다시 보내면 409) |
| GET | `/api/bus/meta`, `/api/bus/overview`, `/api/bus/routes/{route}/geometry·timeseries·stops` | 지도·차트용 |

`logistics`, `field_service`의 predict/advise(문서가 없을 때 ask 포함)는 `501 {"status":"not_implemented"}`를 반환합니다.

---

## 7. 프론트엔드 (Vue 3 + Vite)

화면 구성: 상단 막대(도메인 선택 · 물류·서비스 "준비 중" · 데이터·DB 상태 · LLM/임베딩 설정 · 주간/야간) · 도구줄(날짜 선택과 이전/다음 · "지금" · 시간 슬라이더와 재생 · 화면 프리셋 · 패널 메뉴) · 패널 11개.

패널: 노선 현황 · **서울 지도 노선도(구간별 혼잡도 색, 혼잡 지점 표시)** · 24시간 실제/모델/베이스라인 그래프(아무 곳 클릭 → 해당 시간) · 정류장 구간별 혼잡도 · 선택 노선 배차 현황·추가 배차 필요성 · **배차 권고: 선택 시간대 전체 노선 권고 목록**(노선 클릭 → 지도 선택 + 근거·신뢰도·승인/보류/반려) · **배차 최적화**(시간대를 고르면 노선 × 시간 표에 지금 → 권고 운행횟수, 늘림·줄임 표시, 붐비는데 더 못 늘린 칸 강조, 칸 클릭 → 그 노선·시간으로 이동) · **배차간격 시뮬레이션**(슬라이더로 간격을 바꾸면 전후 최대 혼잡도와 구간별 혼잡도) · 규정 Q&A · 모델 성능 · **권고 이력**(시간대별 묶음 1건씩 · 클릭 → 그 시간대 노선별 저장된 권고 + 날짜·시간 이동, 검토 진행 n/5)

패널 조작 (`frontend/src/layout.js`, `PanelGrid.vue`, 추가 라이브러리 없음):

- 제목줄을 끌어 이동, 오른쪽 아래 모서리로 크기 조절, X 또는 패널 메뉴로 숨기기. 격자 12열, 겹치면 다른 패널이 비켜남
- 그립에 포커스를 두고 화살표 키로 한 칸씩 이동
- 프리셋: 관제 · 배차 계획 · 분석 · 발표 · 규정 검토
- 배치와 테마는 브라우저 localStorage에 저장. 폭 820px 이하에서는 패널을 한 줄로 쌓음
- 노선 번호표 색은 노선 구분용이고, 지도 선 색은 혼잡도(여유·보통·혼잡·매우혼잡)입니다. 혼잡도는 항상 글자와 함께 표시합니다

### UI 템플릿·라이브러리 선택 이유
조사한 후보 (2026-10 기준, GitHub API·npm 확인)

| 후보 | 라이선스 | 검토 결과 |
|---|---|---|
| vue-element-admin (★90k) | MIT | Vue 2 기반, 2024년 이후 갱신 정체 → 제외 |
| vue-vben-admin (★33k) | MIT | 모노레포·권한·다국어까지 포함한 대형 템플릿, 데모 규모에 과함 |
| vue-pure-admin (★20k) | MIT | Element Plus 기반 풀 어드민, 마찬가지로 과함 |
| soybean-admin (★15k) | MIT | **Naive UI 기반** 깔끔한 레이아웃 — 레이아웃 아이디어만 참고 |
| **Naive UI** 2.45 | **MIT** | ✅ 선택: Vue 3 전용, TypeScript, 트리셰이킹, 날짜·슬라이더·탭·접기 등 필요한 컴포넌트 완비, 테마 토큰으로 색 일관성 |
| **ECharts** 6 + vue-echarts 8 | **Apache-2.0 / MIT** | ✅ 차트: 툴팁·기준선(markLine)·SVG 렌더 |
| **Leaflet** 1.9 | **BSD-2-Clause** | ✅ 지도: 키 없이 폴리라인·마커 |
| Esri World Light/Dark Gray Canvas | Esri 이용약관 (출처 표기) | 배경지도 (주간/야간). CARTO 무료 타일은 현재 API 키를 요구해 교체 |
| IBM Plex Sans KR / Mono | SIL OFL 1.1 | 글꼴 (Google Fonts) |

→ 무거운 어드민 템플릿 대신 **Naive UI 컴포넌트 + 직접 구성한 패널 격자**를 택했습니다. 이번 과제의 핵심 화면이 지도·차트·권고 카드라서 로그인·권한·라우팅이 필요 없고, 의존성이 적어야 설치·발표가 안정적이기 때문입니다. 모든 라이브러리는 MIT/Apache-2.0/BSD 계열로 과제·비상업 사용에 제약이 없습니다.

색 규칙 (`frontend/src/theme.js`, `style.css`):

- 혼잡 단계: 여유 파랑·보통 황토·혼잡 주황·매우혼잡 진홍. 항상 글자와 함께 표시합니다.
- 시간대별 승차 그래프: 모델 예측 주황 실선, 실제 검정 실선(야간은 밝은색), 작년 같은 요일 파랑 점선. 예측과 겹쳐도 보이도록 작년 선을 맨 위에 그립니다.
- 지도 노선: 혼잡도 색 선에 테두리를 둘러 지도와 구분합니다. 테두리는 주간 검은색, 야간 밝은색입니다.

로고와 탭 아이콘은 한 곳에서 세 갈래로 나가는 배차를 나타내며, 색칠한 첫 갈래가 현재 구현된 버스입니다.

### LLM 튜닝 — 정확도 + "모르면 모른다" (환각 방지)
평가 세트 `eval/rag_eval.json` 20문항 (배차 실무자 질문 12 + 문서에 답이 없는 질문 8, 함정 질문 포함:
"혼잡도 80% 넘으면 과태료는?", "부산 준공영제 재정지원 규모는?" 등). 채점은 `scripts/eval_rag.py`가 키워드로 자동 판정,
결과는 `eval/results/*.json`에 질문·답변·출처 전체 저장.

단계 번호는 `eval/results/`의 결과 파일 번호와 같습니다 (3·5번 실행은 이 표에 넣지 않음).

| 단계 | 답변 정확 | 거절 정확 | 환각 | 20문항 시간 | 결과 파일 |
|---|---|---|---|---|---|
| 1. 기준선 (Qwen3-1.7B, 조 단위 청크) | 9/12 | 6/8 | **2** | 93초 | `1_base_qwen1.7b.json` |
| 2. 조항 계층 분할 + 프롬프트 강화 (1.7B) | 6/12 | **8/8** | **0** | 109초 | `2_chunk_prompt_qwen1.7b.json` |
| 4. 2 + 1.7B LoRA 파인튜닝 (55건, 3 epoch) | 6/12 | 8/8 | 0 | 48초 | `4_lora_qwen1.7b.json` |
| 6. 2 + 프롬프트 규칙 추가 (1.7B) | 10/12 | 7/8 | **1** | - | `6_prompt_rules_qwen1.7b.json` |
| 7. 6 + 거절 표현 보강 (1.7B) ✅ 팀 공통 모델 | **10/12** | **8/8** | **0** | 203초 (RTX 3050) | `7_prompt_rules_refusal_hints_qwen1.7b.json` |

- **1 → 2 (환각 제거)**: 긴 조문을 항(①)·호(1.)·목(가.) 단위로 나누고 상위 문장을 함께 붙여(빵부스러기) 검색 정확도를 높이고,
  프롬프트에 "근거의 대상(시내/시외/택시·지역)이 질문과 다르면 쓰지 말 것", "답할 수 없으면 정해진 문장 그대로" 규칙을 추가.
  "명시되지 않았습니다" 같은 우회 표현도 `NOT_FOUND_HINTS`로 잡아 '찾을 수 없음'으로 통일.
  기준선이 지어내던 과태료 금액(R6)이 사라졌지만, 1.7B는 **근거가 있는데도 거절**하는 과잉 거절(A9·A10·A12)이 생김.
- **4 (LoRA)**: 수업 PEFT 실습 방식(r=16, 답변 토큰만 손실, `scripts/build_lora_data.py` → `scripts/finetune_lora.py`). 학습 데이터는
  평가에 쓰지 않은 조항으로 만든 답변 31 + 거절 24건(실제 검색 결과를 근거로 사용). 과잉 거절은 고쳤지만(A9·A10·A12 정답),
  학습 정답을 한 문장(평균 68자)으로 써서 **답이 짧아지며 조건이 누락**(하반기 기한, 휴식시간 예외 등). → 데이터 55건으로는 형식은 배우지만
  내용 완결성은 프롬프트 보강(6·7단계)이 더 효과적. 어댑터는 `LOCAL_ADAPTER`로 켤 수 있음.
- **남은 오류**: 지금 규정 40문항에서 1.7B는 답할 24문항 중 18개 정답, 거절할 16문항 중 15개 거절, 지어낸 답 1개 (`eval/results/rag40_qwen1.7b_1.json`).
  같은 24문항으로 검색만 다시 재면 1순위 15 · 3위 안 19 · 4위 안 20문항이고 A14·A15·A19·A24는 4위 안에 없음 (`eval/results/rag_retrieval_24_20261204.json`, 2026-12-04, 이슈 #65) → 검색에서 놓치는 문항도 있음. 모든 답변에 출처 원문을 함께 표시하고 담당자 검토를 전제로 함.

```bash
python scripts/eval_rag.py --name my_run                                # 평가
python scripts/build_lora_data.py && python scripts/finetune_lora.py    # LoRA (MPS 약 4시간)
python scripts/eval_rag.py --name my_lora --adapter models/llm/qwen3-1.7b-rag-lora
```

---

## 8. 검증 체크리스트

| 항목 | 결과 |
|---|---|
| 새 venv 설치 후 README 절차대로 백엔드·프론트 실행 | ✅ |
| 샘플 데이터만으로 학습 → /predict → /ask → /advise | ✅ (`pytest` 자동 검증) |
| 모델 MAE · 베이스라인 MAE · 개선율 출력·저장 | ✅ 학습 로그 + `metrics.json` |
| 시간 순서 분할 (미래 누수 없음) | ✅ assert + 테스트 |
| /ask 출처 첨부, 근거 없는 질문 "찾을 수 없음" | ✅ 유사도 임계값(bge 0.55) + LLM 판단 2단계 |
| /advise: 예상 승객·혼잡도·권고 간격·근거·needs_review | ✅ |
| Qwen3 ↔ OpenAI 전환, 키 없으면 명확한 오류 | ✅ 400 `OPENAI_API_KEY가 설정되지 않았습니다…` |
| logistics·field_service "미구현" 응답 | ✅ 501 |
| 예측·권고 MariaDB 저장 | ✅ `prediction_log`, `advisory_log`, `advisory_batch`, `qa_log` |
| .env·데이터·모델 미커밋 | ✅ `.gitignore` (스냅샷은 커밋 아닌 Release 첨부) |
| GitHub private | ⚠ 현재 public. 명세는 private 요구 |

---

## 9. 한계와 다음 단계

- **macOS OpenMP 충돌**: xgboost(Homebrew libomp)와 torch(내장 libomp)를 한 프로세스에 올리면 segfault → 학습 스크립트는 torch 없이, API 서버는 xgboost 없이 동작하도록 분리하고 **예측은 학습 시 배치로 미리 계산**합니다 (향후 21일 포함).
- 운행횟수를 "사전에 정해진 배차 계획"으로 보고 같은 시간대 값을 피처로 사용합니다. 미래 날짜는 실측 기간 중 요일유형이 같은 가장 최근 날의 값을 계획으로 가정합니다.
- 새 주 데이터 공개(매주 월요일) → 다운로드·재학습은 현재 수동입니다. 스케줄러로 자동화하면 예측 구간이 매주 자동으로 갱신됩니다.
- 혼잡도는 승차 예측에 구간 환산 비율(2026-08-24 ~ 09-28 평균)을 곱해 추정하므로, 노선 개편·이벤트 등 구조 변화에는 둔감합니다.
- 원본 자료의 시간 기준이 서로 다릅니다(구간 재차인원은 기점 출발 시각, 승차·운행횟수는 정류장 통과 시각). 공식 설명서가 아니라 자료의 모양으로 확인한 것이며(예: 첫차 직후 4시대에 버스가 아직 도착하지 못한 종점 근처 구간에도 재차인원이 있음), 혼잡도는 출발 시각 기준으로 맞춰 계산합니다. 그래서 심야(기점 출발이 없는 23~3시대)는 혼잡도·권고 대상이 아닙니다.
- 배차 방식 성능 비교(평가 구간 2026-09-30 ~ 12-06, 6,498칸 · 335 노선·일, 2026-12-17 데이터 갱신 뒤): 과밀 칸 현행 1,196(18.4%) → 규칙 667(10.3%, 운행 +3.2%, 새 인가대수 초과 31 노선·일) · 그리디 461(7.1%, +8.7%) · 정수계획 477(7.3%, +8.7%) · 정수계획 감차 허용 479(7.4%, +5.0%) (`eval/results/backtest.json`. 최대 혼잡 구간 상한·인가대수 −2대 반영, 규칙도 같은 여유. 튜닝 구간 표와 고른 가중치는 갱신 전과 같음). 고정 운행시간과 비교(같은 평가 구간, `eval/results/runtime_compare_4.json`): 고정 운행시간으로 짠 계획은 과밀 7.93%·운행 +4.9%, 시간대별 표로 짠 계획(서비스 기본값)은 7.37%·+5.0%. 그날 실제 운행시간으로 다시 재면 335 노선·일 중 고정 계획은 53일, 시간대별 계획은 24일(14일은 1대 이하, 21일은 272번)이 인가대수를 넘음. 한 바퀴 운행시간 오차는 시간대별 표 5.0분 · 고정 15.3분. 갱신 전 값은 `runtime_compare_1·2.json`(9/30~11/01, 160 노선·일), `runtime_compare_3.json`(9/30~11/29, 300 노선·일). 최적화를 해도 7%가 남는 것은 3주 앞 승객 예측이 빗나간 칸과 최소 배차간격·인가대수에 막힌 칸 때문입니다. 정원 55명·임계값은 `app/config.py`에서 조정합니다.
- 교통 반영 범위: 버스 대수는 **과거 실측의 시간대별 운행시간**(평소 반복되는 출퇴근 정체)만 반영합니다. 그날의 사고·공사·돌발 정체(실시간)와 길안내 탑승 시간은 반영하지 않습니다 (이슈 #42 방법 2·길안내는 미정).
- 로컬 LLM(Qwen3-1.7B)도 틀리는 문항이 남아 있어(규정 40문항 중 답할 24문항 정답 18, 지어낸 답 1, `eval/results/rag40_qwen1.7b_1.json`), 출처 조항 원문(스니펫)을 함께 보여 줍니다. (7장 "LLM 튜닝" 참고)
- 배경지도(Esri)는 키 없이 쓸 수 있지만 지명이 영어입니다. 서울 기준 밝은 타일이 확대 13까지만 있어, 주간 화면은 그 이상 확대하면 13 타일을 늘려서 표시합니다(조금 흐림).
- 2차 스프린트: 버스위치정보 API로 실시간 차량 위치 오버레이, 물류·출동 도메인 어댑터 구현.

---

## 10. 팀원 역할

구성 요소(C) 번호는 [제출 추적표](docs/submission/추적표.md) 1절과 같습니다. 각자 `feat/이름-기능` 브랜치에서 작업하고 `dev`로 PR을 올리며, 모든 PR은 1명 이상 리뷰한 뒤 병합합니다.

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
