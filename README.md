# Complaint Extractor (v1)

Reads customer complaints from a CSV, extracts issue type, urgency and meter
number with rule-based Python, stores them in SQLite, and exposes them
through a FastAPI REST API. Uses synthetic data only.

## Run
    python ingest.py
    uvicorn main:app --reload
    open http://127.0.0.1:8000/docs

## Test
    python -m pytest -v

## Files
- extract.py: rule-based extraction
- db.py: SQLite connection and saving
- ingest.py: CSV -> extract -> database (safe to re-run)
- main.py: FastAPI endpoints
- test_app.py: unit and API tests

## Known limitations (v1)
- "Smart meter 90551 not sending data to the app" gets urgency 2, because
  no rule covers it.
- Rules only know the keywords I wrote, so new wording is missed.

## Next
- v2: replace the rules with an LLM returning schema-validated JSON,
  and compare both versions on 10 messy messages.