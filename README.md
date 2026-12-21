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

## Results (18 hand-labeled synthetic messages)

| Set | System | issue_type range | urgency exact range | urgency within 1 range | meter_no range |
|---|---|---:|---:|---:|---:|
| 10-message dev set | Rules | 10/10-10/10 | 10/10-10/10 | 10/10-10/10 | 10/10-10/10 |
| 10-message dev set | LLM | 10/10-10/10 | 10/10-10/10 | 10/10-10/10 | 10/10-10/10 |
| Fresh held-out 8 | Rules | 4/8-4/8 | 5/8-5/8 | 5/8-5/8 | 8/8-8/8 |
| Fresh held-out 8 | LLM | 8/8-8/8 | 8/8-8/8 | 8/8-8/8 | 8/8-8/8 |

Urgency rubric: 5 = safety hazard; 4 = outage or explicit immediate-action
demand; 3 = service problem needing correction; 2 = routine request or
problem; 1 = no action needed. If multiple levels apply, use the highest.
Return only the first meter number; information questions without a reported
problem are `other`, urgency 1.

The original v2 LLM baseline already had the `safety` schema category; adding
the written rubric raised its 10-message exact-urgency score from 6/10 to 9/10.
The development set was used for tuning, so those results are not independent.
On the fresh held-out set, the LLM matched all eight labels in each of three
runs; this small synthetic sample is only a rough signal. The retired 5-message
set is not reused; its prior LLM urgency score varied from 3/5 to 4/5.

## Known limitations
- Keyword rules still miss some question intent and unfamiliar issue wording.
- Eight held-out synthetic messages are not enough to establish generalization.
- The LLM meter field supports one meter number only.