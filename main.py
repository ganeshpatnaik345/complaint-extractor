from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from db import get_conn, init_db

init_db()
app = FastAPI(title="Complaint Extractor")


class Result(BaseModel):
    id: int
    customer: str
    message: str
    issue_type: str
    urgency: int
    meter_no: str | None = None


@app.get("/api/results", response_model=list[Result])
def list_results(issue_type: str | None = None):
    query, params = "SELECT * FROM results", []
    if issue_type:
        query += " WHERE issue_type = ?"
        params.append(issue_type)
    with get_conn() as conn:
        rows = conn.execute(query, params).fetchall()
    return [dict(r) for r in rows]


@app.get("/api/results/{result_id}", response_model=Result)
def get_result(result_id: int):
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM results WHERE id = ?", (result_id,)
        ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Result not found")
    return dict(row)