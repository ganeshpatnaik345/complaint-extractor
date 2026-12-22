# Complaint Extractor (v4)

Reads customer complaints from a CSV, extracts issue type, urgency and meter
number with rule-based Python and an LLM, stores results in SQLite, and exposes
them through a FastAPI REST API. Uses synthetic data only.

## Run
    python ingest.py
    uvicorn main:app --reload
    open http://127.0.0.1:8000/docs

## Test
    python -m pytest -v

## Compare and evaluate
    python compare.py
    python evaluate.py answer_key.json --runs 3
    python evaluate.py heldout3_key.json --runs 3

## Files
- extract.py: rule-based extraction
- llm_extract.py: schema-validated LLM extraction with retries
- compare.py: side-by-side comparison on 10 messages
- evaluate.py: score rules and LLM results against a labeled JSON key
- rubric.md: urgency labeling rubric
- answer_key.json: 10-message development labels
- heldout3_key.json: latest fresh held-out labels
- predictions3.md: predictions recorded before the latest held-out runs
- runs/: JSON details for each evaluation run
- results.md: archived baselines and repeated evaluation scores
- docs/: synthetic policy pages for the RAG retrieval exercise
- chunking.py and retrieve.py: passage chunking and BM25 keyword retrieval
- eval_retrieval.py: hit@1, hit@3, MRR, and unanswerable top-score evaluation
- rag_questions_v1.json: original 10-question retrieval key
- rag_questions.json: expanded 14-question retrieval key
- rag_answer.py and eval_answers.py: citation-validated answers and answer scoring
- test_rag.py: fake-model tests for citations, refusal, and untrusted input
- db.py: SQLite connection and saving
- ingest.py: CSV -> extract -> database (safe to re-run)
- main.py: FastAPI endpoints
- test_app.py: unit and API tests
- test_llm_extract.py and test_evaluate.py: schema/retry and scoring tests

## Current evaluation (10 dev + 9 fresh held-out messages, 3 runs each)

| Set | System | issue_type | urgency exact | meter_no | all fields correct |
|---|---|---:|---:|---:|---:|
| 10-message dev | Rules | 10/10 | 10/10 | 10/10 | 10/10 |
| 10-message dev | LLM | 10/10 | 10/10 | 10/10 | 10/10 |
| Fresh held-out (9) | Rules | 9/9 | 7/9 | 9/9 | 7/9 |
| Fresh held-out (9) | LLM | 8/9 | 9/9 | 9/9 | 8/9 |

- Rules were tuned on the dev set; their perfect dev result is not evidence of
  general quality. They got 7/9 fresh-held-out messages completely right.
- Rules were patched after earlier held-out failures, so their improved score
  reflects fixed vocabulary gaps, not proven generalization.
- On 9 further messages both systems were close on issue type; the LLM followed
  the urgency rubric better (9/9 vs 7/9). Sample sizes are small.
- The LLM got 8/9 fresh-held-out messages completely right and was stable across
  three runs. The remaining miss was the issue type for a resolved bill thank-you.
- The 9-message fresh set was written and labeled before evaluation; no prompt,
  schema, or rules changes followed. Repeated runs show stability, not three
  independent tests.
- Boundary-aware matching avoids substring and long-number truncation errors;
  the schema/retry rejects out-of-range meter numbers. The 4-6 digit meter
  format is an assumption and has not been verified against a utility source.

Limitations: synthetic data, tiny test sets, and labels written by one person.
The complaint tags and escaping reduce prompt-injection exposure but do not
guarantee truthfulness; model outputs should not trigger actions without
independent checks. The original v2 LLM baseline already had the `safety`
schema category. Earlier held-out sets are retired after review.

## RAG: policy Q&A with citations

Pipeline: synthetic Markdown policies -> paragraph chunks with ids -> BM25
retrieval (top 3) -> LLM answers using only retrieved passages. The response
schema validates `answerable`, `answer`, and `citations`; invented citation ids
and uncited answers are rejected and retried.

Install the retrieval dependency, then list chunks and run both evaluations:

    python -m pip install rank-bm25
    python chunking.py
    python retrieve.py
    python eval_retrieval.py
    python eval_answers.py

Results (14 hand-written questions, synthetic documents):
- Retrieval: hit@1 10/11, hit@3 11/11, MRR 0.95. The two-chunk question
  needed rank 2 to retrieve both expected chunks.
- Answers: 14/14 checks passed in each of three runs, including 3/3 correct
  refusals. Manual review found the answers faithful to the cited passages.
- Limits: tiny corpus (10 chunks); the questions and answer facts were written
  by the same person who wrote the documents; every question shared at least
  one word with its answer passage. The answer model was not tested with a
  wrong or missing passage. Harder near-miss and no-keyword questions are next.

See `results.md` for outputs and run-to-run wording differences. `test_rag.py`
uses a fake model to cover schema validation, citation allow-listing, refusal,
and escaped untrusted input.

## Known limitations
- Keyword rules still miss some question intent and unfamiliar issue wording.
- Nine held-out synthetic messages are not enough to establish generalization.
- The LLM meter field supports one meter number only.