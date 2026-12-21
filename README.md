# Complaint Extractor (v2)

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

## Known limitations
- "Smart meter 90551 not sending data to the app" gets urgency 2, because
  no rule covers it.
- Rules only know the keywords I wrote, so new wording is missed.