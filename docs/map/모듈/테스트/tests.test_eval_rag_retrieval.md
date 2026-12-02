---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_eval_rag_retrieval.py"
owners:
  - "김주혜"
  - "오정훈"
features:
  - "F-26"
aliases:
  - "test_eval_rag_retrieval.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-26"
  - "owner/김주혜"
  - "owner/오정훈"
---

# tests.test_eval_rag_retrieval

> [!info] 이 파일 한눈에
> **하는 일** — eval_rag.py --retrieval-only 순수 함수 테스트 (임베딩·LLM 없이 가짜 kb 사용)
> **어느 기능의 일부인가** — [[F-26 법규 답변 정확도 개선]] (오정훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[김주혜]], [[오정훈]]

- 원문: [tests/test_eval_rag_retrieval.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py) (98줄)
- 계층: [[테스트]]
- 기능: [[F-26 법규 답변 정확도 개선]]
- 고친 사람 (커밋 많은 순): [[김주혜]], [[오정훈]]

## 테스트 함수 (9개)

- `test_rank_1_3_none`
- `test_empty_hits`
- `test_prefix_hang_ho_mok`
- `test_article_boundaries`
- `test_whitespace_normalization_and_none`
- `test_any_gold_element_matches`
- `test_eval_excludes_refuse_and_computes_mrr`
- `test_eval_k_below_3_uses_top3_for_hit3_and_slice_for_rank`
- `test_eval_empty_search_and_no_targets`

## 주요 정의

- def [`hit`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L13)
- def [`gold`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L17)
- class [`FakeKB`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L21)
    - [search](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L25)
- def [`test_rank_1_3_none`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L30)
- def [`test_empty_hits`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L37)
- def [`test_prefix_hang_ho_mok`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L41)
- def [`test_article_boundaries`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L48)
- def [`test_whitespace_normalization_and_none`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L54)
- def [`test_any_gold_element_matches`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L60)
- def [`test_eval_excludes_refuse_and_computes_mrr`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L65)
- def [`test_eval_k_below_3_uses_top3_for_hit3_and_slice_for_rank`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L83)
- def [`test_eval_empty_search_and_no_targets`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_rag_retrieval.py#L92)
