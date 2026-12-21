# Complaint Extractor (v3)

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

Run the held-out evaluation only after finalizing the extraction prompt and
rules; do not use its results to tune them:

    python evaluate.py heldout_key.json

## Files
- extract.py: rule-based extraction
- llm_extract.py: schema-validated LLM extraction with retries
- compare.py: side-by-side comparison on 10 messages
- evaluate.py: score rules and LLM results against a labeled JSON key
- rubric.md: urgency labeling rubric
- answer_key.json and heldout_key.json: benchmark and held-out labels
- db.py: SQLite connection and saving
- ingest.py: CSV -> extract -> database (safe to re-run)
- main.py: FastAPI endpoints
- test_app.py: unit and API tests

## Results

| Set | Version | issue_type | urgency exact | urgency within 1 | meter_no |
|---|---|---:|---:|---:|---:|
| 10 messages | v2 rules | 9/10 | 3/10 | 9/10 | 9/10 |
| 10 messages | v3 rules | 10/10 | 4/10 | 10/10 | 10/10 |
| 10 messages | v2 LLM | 10/10 | 6/10 | 10/10 | 10/10 |
| 10 messages | v3 LLM | 10/10 | 9/10 | 10/10 | 10/10 |
| Held-out 5 | v3 LLM | 4/5 | 4/5 | 5/5 | 4/5 |

Urgency rubric: 5 = safety hazard; 4 = outage or immediate-fix demand; 3 =
service problem needing correction; 2 = routine problem or request; 1 = no
action needed.

On the 10-message set, v3 improved rules issue-type and meter extraction, and
LLM exact urgency. Held-out LLM issue-type and meter scores matched v2, while
exact urgency improved on the first run. A repeated run changed one held-out
urgency label (3 to 2); with only 15 messages, these results are rough signals,
not proof.

## Known limitations
- "Smart meter 90551 not sending data to the app" gets urgency 2, because
  no rule covers it.
- Rules only know the keywords I wrote, so new wording is missed.