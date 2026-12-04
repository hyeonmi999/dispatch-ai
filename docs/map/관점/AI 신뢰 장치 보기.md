---
generated: dispatch-ai-vault
kind: "관점"
tags:
  - "dispatch-ai/관점"
---
[[00 홈|← 홈]] · 관점: **AI 신뢰 장치**

# AI 신뢰 장치 보기

여러 기능에 걸친 횡단 관심사입니다. 한 줄 요약: **숫자는 코드가, 결정은 사람이, LLM은 이해·설명만.**

## 질문 하나에 안전장치가 끼어드는 곳 (개념도)

빨간 칸이 안전장치, 점선 칸은 켜야 동작하는 선택 기능, 초록은 사람의 결정입니다.

```mermaid
flowchart TB
    Q([질문]) --> C{"기능을 골랐나?<br/>(키워드 규칙)"}
    C -->|버스와 무관| OUT["범위 밖 안내<br/>기능을 부르지 않음"]:::guard
    C -->|모름| LR["(선택, 기본 끔)<br/>LLM이 기능 이름 하나만 고름"]:::opt
    C -->|골랐음| S{"노선·날짜가<br/>다 있나?"}
    LR --> S
    S -->|빠짐| ASK["되묻기<br/>기본값을 지어내지 않음"]:::guard
    S -->|있음| F["기능 실행<br/>예측·권고·규정·길안내·시뮬·최적화"]
    F --> K{"규정 질문?"}
    K -->|예| R{"검색 점수 ≥ 임계값<br/>볼 수 있는 등급?"}
    R -->|아니오| NF["찾을 수 없음<br/>LLM을 부르지 않음"]:::guard
    R -->|예| X{"등급 문서를<br/>OpenAI로?"}
    X -->|예| EV["근거 조항만 돌려줌<br/>외부로 보내지 않음"]:::guard
    X -->|아니오| GEN["LLM이 근거로 답 작성<br/>우회 거절은 찾을 수 없음으로"]
    K -->|아니오| TPL["코드가 만든 문장 틀<br/>숫자는 기능 결과에서만"]
    TPL --> V["숫자 검증<br/>verify_numbers"]:::guard
    V --> N{"use_llm?"}
    N -->|예| NOTE["LLM 확인 한 줄<br/>판단 낱말이 있으면 버림"]:::guard
    N -->|아니오| DONE
    NOTE --> DONE
    GEN --> DONE
    EV --> DONE
    DONE["응답 + needs_review=true"] --> H(["배차 담당자가<br/>승인·보류·반려"]):::human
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

| 장치 | 기능 |
|---|---|
| [[AI 신뢰 장치 보기#모든 권고는 사람이 결정\|모든 권고는 사람이 결정]] | [[F-04 규칙 기반 배차 권고\|F-04]] [[F-07 권고 검토·이력\|F-07]] [[F-13 전 노선 배차 최적화 알고리즘\|F-13]] [[R-3 모델 점검·재학습 권고\|R-3]] |
| [[AI 신뢰 장치 보기#숫자는 LLM이 만들지 않음\|숫자는 LLM이 만들지 않음]] | [[F-25 배차 상담 챗봇\|F-25]] |
| [[AI 신뢰 장치 보기#숫자 검증\|숫자 검증]] | [[F-25 배차 상담 챗봇\|F-25]] |
| [[AI 신뢰 장치 보기#기능 선택은 키워드 규칙 먼저\|기능 선택은 키워드 규칙 먼저]] | [[F-25 배차 상담 챗봇\|F-25]] [[F-33 챗봇 채점 문제집\|F-33]] |
| [[AI 신뢰 장치 보기#빠진 값은 되묻고, 범위 밖은 부르지 않음\|빠진 값은 되묻고, 범위 밖은 부르지 않음]] | [[F-25 배차 상담 챗봇\|F-25]] |
| [[AI 신뢰 장치 보기#근거가 없으면 '찾을 수 없음'\|근거가 없으면 '찾을 수 없음']] | [[F-05 법규 질의응답 (RAG)\|F-05]] [[F-26 법규 답변 정확도 개선\|F-26]] |
| [[AI 신뢰 장치 보기#열람 등급과 외부 전송 차단\|열람 등급과 외부 전송 차단]] | [[F-37 문서 열람 등급 제한\|F-37]] [[F-36 법규 문서 관리 백오피스\|F-36]] [[F-05 법규 질의응답 (RAG)\|F-05]] |
| [[AI 신뢰 장치 보기#미래를 보지 않는 학습\|미래를 보지 않는 학습]] | [[F-02 승객 수 예측\|F-02]] [[F-11 승객 수 상한 예측\|F-11]] [[F-14 배차 방식 성능 비교\|F-14]] |
| [[AI 신뢰 장치 보기#평균이 아니라 상한으로 증차 판단\|평균이 아니라 상한으로 증차 판단]] | [[F-11 승객 수 상한 예측\|F-11]] [[F-13 전 노선 배차 최적화 알고리즘\|F-13]] |
| [[AI 신뢰 장치 보기#예측이 낡으면 알림\|예측이 낡으면 알림]] | [[R-3 모델 점검·재학습 권고\|R-3]] |
| [[AI 신뢰 장치 보기#개인 위치는 남기지 않음\|개인 위치는 남기지 않음]] | [[F-28 버스 길안내 (챗봇)\|F-28]] [[F-24 최적화·챗봇 이력 DB\|F-24]] |
| [[AI 신뢰 장치 보기#오류는 한 형식으로\|오류는 한 형식으로]] | [[F-00 공통 플랫폼·도메인 확장\|F-00]] [[F-21 개발 룰·API 규격 확정\|F-21]] |

## 모든 권고는 사람이 결정

권고·최적화·재학습 권고 응답에 needs_review=true. 담당자가 승인·보류·반려하고 이력에 남김

- [[app.core.advisor]] [`finalize`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/advisor.py#L24)
- [[app.db.repository]] [`review_advisory`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L293)
- [[app.db.repository]] [`save_retrain_review`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L325)
- 기능: [[F-04 규칙 기반 배차 권고]] · [[F-07 권고 검토·이력]] · [[F-13 전 노선 배차 최적화 알고리즘]] · [[R-3 모델 점검·재학습 권고]]

## 숫자는 LLM이 만들지 않음

숫자·권고·혼잡 단계가 든 답변은 코드가 만든 문장 틀 그대로. LLM은 켰을 때 확인 한 줄만 붙이고, 그 줄에 판단 낱말이 있으면 버림 (이슈 #21)

- [[app.core.agent]] [`_note`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L908)
- [[app.core.agent]] [`safe_note`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L901)
- 기능: [[F-25 배차 상담 챗봇]]

## 숫자 검증

답변의 모든 숫자가 기능 결과(facts)나 질문 값(slots)에 있는지 코드가 다시 확인 (화면의 '숫자 검증 통과')

- [[app.core.agent]] [`verify_numbers`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L349)
- [[app.core.agent]] [`same_numbers`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L428)
- [[app.core.agent]] [`keeps_meaning`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L517)
- 기능: [[F-25 배차 상담 챗봇]]

## 기능 선택은 키워드 규칙 먼저

같은 질문에 늘 같은 기능이 불리도록 규칙이 고름. 규칙이 모를 때만 LLM에게 묻는 옵션(기본 끔)

- [[app.core.agent]] [`classify`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L119)
- [[app.core.agent]] [`_llm_route`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L943)
- 기능: [[F-25 배차 상담 챗봇]] · [[F-33 챗봇 채점 문제집]]

## 빠진 값은 되묻고, 범위 밖은 부르지 않음

노선·날짜가 없으면 지어내지 않고 되묻기(clarify). 버스와 무관한 질문은 기능을 부르지 않음(out_of_scope)

- [[app.core.agent]] [`_clarify`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L953)
- [[app.core.agent]] [`run`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L967)
- 기능: [[F-25 배차 상담 챗봇]]

## 근거가 없으면 '찾을 수 없음'

검색 점수가 임계값 미만이면 LLM을 부르지 않음. 우회 거절 표현(NOT_FOUND_HINTS)도 '찾을 수 없음'으로 통일

- [[app.core.rag]] [`ask`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L485)
- [[app.core.rag]] [`search`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L441)
- 기능: [[F-05 법규 질의응답 (RAG)]] · [[F-26 법규 답변 정확도 개선]]

## 열람 등급과 외부 전송 차단

역할(citizen·staff·admin)이 볼 수 없는 문서는 검색에서 빠짐. 공개가 아닌 문서는 OpenAI로 보내지 않음 (이슈 #28)

- [[app.core.rag]] [`_guard_external_embedding`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L355)
- [[app.core.rag]] [`has_non_public_documents`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L322)
- 기능: [[F-37 문서 열람 등급 제한]] · [[F-36 법규 문서 관리 백오피스]] · [[F-05 법규 질의응답 (RAG)]]

## 미래를 보지 않는 학습

시간순 분할만, 모든 lag는 21일 이상 과거, train < early < valid를 assert. 값은 튜닝 구간에서 고르고 평가 구간은 채점만

- [[app.domains.bus.forecaster]] (파일 전체)
- [[app.domains.bus.features]] (파일 전체)
- 기능: [[F-02 승객 수 예측]] · [[F-11 승객 수 상한 예측]] · [[F-14 배차 방식 성능 비교]]

## 평균이 아니라 상한으로 증차 판단

'10번 중 9번은 이보다 적게 탄다'는 P90 승객 수로 최적화

- [[app.domains.bus.calibration]] (파일 전체)
- 기능: [[F-11 승객 수 상한 예측]] · [[F-13 전 노선 배차 최적화 알고리즘]]

## 예측이 낡으면 알림

미리 만든 예측과 나중 실측을 주별로 비교해 재학습 권고 → 담당자 검토

- [[app.domains.bus.drift]] [`judge`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/drift.py#L75)
- 기능: [[R-3 모델 점검·재학습 권고]]

## 개인 위치는 남기지 않음

길안내에 쓴 현재 위치 좌표를 대화 기록에서 뺌

- [[app.db.repository]] [`without_location`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L141)
- 기능: [[F-28 버스 길안내 (챗봇)]] · [[F-24 최적화·챗봇 이력 DB]]

## 오류는 한 형식으로

오류 응답은 {status, detail}. 미구현 도메인은 501, OpenAI 키가 없으면 400과 안내

- [[app.main]] (파일 전체)
- [[app.core.llm]] [`LLMConfigError`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/llm.py#L28)
- 기능: [[F-00 공통 플랫폼·도메인 확장]] · [[F-21 개발 룰·API 규격 확정]]

> [!quote]- 결정 기록: 외부로 나가는 데이터 (2026-11-22 확인, oh-evaluation Task S-3) · [원문](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/docs/decisions.md)
> 코드를 읽고 적은 **지금 상태**입니다. 규칙을 새로 정한 것이 아닙니다. 수업 기준은 "내부 데이터는 로컬 LLM·로컬 임베딩, 공개 지식(법규·표준)은 상용 LLM 가능"입니다.
>
> 기본값은 모두 로컬입니다: `DEFAULT_LLM=qwen`, `DEFAULT_EMBEDDING=bge` (`app/config.py:71-72`), 챗봇의 `use_llm`은 `False` (`app/core/schemas.py`의 `ChatRequest`). 요청에서 `llm="openai"`나 `embedding="openai"`를 고르면 아래 내용이 OpenAI로 갑니다.
>
> | 무엇이 나가는가 | 언제 | 코드 위치 | 내용의 성격 |
> |---|---|---|---|
> | 기능 결과(노선·날짜·시간·예측 승객 수·권고) + 문장 틀 답변 + 사용자가 친 질문 | 챗봇 예측·권고, `use_llm=true` 이고 `llm="openai"` | `app/core/agent.py:786-789`, `:944-945` | 공개 데이터로 만든 예측값. 질문 원문은 사용자가 적은 그대로 |
> | 검색된 규정 조각(역할로 거른 뒤) + 질문 | 규정 질문·권고 근거, `use_llm=true` 이고 `llm="openai"` | `app/core/rag.py:453-455`, `app/core/advisor.py:21` | 기본 문서는 공개 법령·조례·보도자료. **`staff`·`admin` 역할이면 "내부"·"제한" 등급 조각도 그대로 포함** |
> | 질문 원문 (임베딩) | `embedding="openai"` | `app/core/rag.py:392` | 사용자가 적은 그대로 |
> | 등록된 문서 전체의 조각 (임베딩) | `embedding="openai"`로 색인을 처음 만들거나 다시 만들 때 | `app/core/rag.py:327` | **등급과 관계없이 모든 문서** |
>
> 나가지 않는 것: 이전 대화(`history`), 현재 위치(`location`), 길안내·노선 정보·시뮬레이션·최적화 결과(이 기능들은 LLM이 다시 쓰지 않음, `agent.py:944`), 이력 DB의 내용.
>
> **2026-11-25 차단 구현 (이슈 #28, 정책은 김주혜 결정 — `docs/requests/2026-11-24-kim.md`)**: 위 표의 굵은 글씨 두 곳을 요청 전에 막습니다. 볼 권한이 있다는 것과 외부로 보내도 된다는 것은 별개로 봅니다.
>
> | 경우 | 동작 | 코드 |
> |---|---|---|
> | 근거에 공개가 아닌 문서가 있고 `llm="openai"`, `use_llm=true` | OpenAI를 부르지 않고 근거 조항만 돌려줌 (`answer: null`, `note`에 이유). 로컬 모델로 바꿔 부르지도 않음 | `KnowledgeBase.ask` |
> | 공개가 아닌 문서가 하나라도 등록돼 있고 `embedding="openai"` | 색인 생성과 질문 검색을 요청 전에 거부 (400, 문서 이름은 알리지 않음). 비활성 문서도 색인에 들어가므로 포함 | `KnowledgeBase._guard_external_embedding` |
> | 전부 공개 문서 + 명시적 OpenAI 선택 | 예전과 같음 | — |
>
> 등급은 저장된 색인이 아니라 지금의 문서 목록에서 읽습니다(등급을 바꿔도 색인은 그대로 쓰이므로). 등급이 없는 기본 법령은 공개로, 모르는 등급 값은 공개가 아닌 것으로 봅니다. 예측·권고 답변의 문장 다듬기(표의 첫 줄)는 공개 데이터로 만든 값이라 그대로 둡니다. 이미 보낸 내용을 회수한다는 뜻은 아닙니다.
