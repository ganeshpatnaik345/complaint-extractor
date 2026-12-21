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
    python evaluate.py answer_key.json
    python evaluate.py heldout2_key.json

## Files
- extract.py: rule-based extraction
- llm_extract.py: schema-validated LLM extraction with retries
- compare.py: side-by-side comparison on 10 messages
- evaluate.py: score rules and LLM results against a labeled JSON key
- rubric.md: urgency labeling rubric
- answer_key.json: 10-message development labels
- heldout2_key.json: fresh held-out labels
- predictions.md: predictions recorded before the fresh held-out runs
- results.md: archived baseline and repeated v4 scores
- db.py: SQLite connection and saving
- ingest.py: CSV -> extract -> database (safe to re-run)
- main.py: FastAPI endpoints
- test_app.py: unit and API tests

## Evaluation (hand-labeled synthetic messages, 3 runs each)

| Set | System | issue_type | urgency exact | meter_no |
|---|---|---:|---:|---:|
| 10-message dev | Rules | 10/10 | 10/10 | 10/10 |
| 10-message dev | LLM | 10/10 | 10/10 | 10/10 |
| Fresh held-out (8) | Rules | 4/8 | 5/8 | 8/8 |
| Fresh held-out (8) | LLM | 8/8 | 8/8 | 8/8 |

- Complete-message accuracy was 10/10 for both systems on the dev set; on the
  fresh held-out set it was 4/8 for rules and 8/8 for the LLM.
- The rules were tuned on the dev set, so their perfect dev score is not
  evidence of general quality. On unseen messages they reached 4/8 issue type
  and 5/8 urgency.
- The LLM held 8/8 on unseen messages across three runs. With only 8 synthetic
  messages, this is promising, not proof; repeated runs show stability, not
  independent evidence.
- Changes that mattered: a written urgency rubric with "highest level wins",
  and a schema that rejects multiple meter numbers so the retry loop can
  correct them.

Limitations: synthetic data, tiny test sets, and labels written by one person.
The original v2 LLM baseline already had the `safety` schema category. The
retired 5-message set is not reused; its prior LLM urgency score varied from
3/5 to 4/5.

## Known limitations
- Keyword rules still miss some question intent and unfamiliar issue wording.
- Eight held-out synthetic messages are not enough to establish generalization.
- The LLM meter field supports one meter number only.