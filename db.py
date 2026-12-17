import sqlite3

DB_PATH = "complaints.db"


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS results (
                id INTEGER PRIMARY KEY,
                customer TEXT NOT NULL,
                message TEXT NOT NULL,
                issue_type TEXT NOT NULL,
                urgency INTEGER NOT NULL,
                meter_no TEXT
            )""")


def save_result(rec: dict):
    with get_conn() as conn:
        conn.execute("""
            INSERT OR REPLACE INTO results
            (id, customer, message, issue_type, urgency, meter_no)
            VALUES (:id, :customer, :message, :issue_type, :urgency, :meter_no)
        """, rec)