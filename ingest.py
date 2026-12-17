import csv
from db import init_db, save_result
from extract import extract_info


def ingest(path: str = "data/complaints.csv") -> int:
    init_db()
    count = 0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            info = extract_info(row["message"])
            save_result({
                "id": int(row["id"]),
                "customer": row["customer"],
                "message": row["message"],
                **info,
            })
            count += 1
    return count


if __name__ == "__main__":
    print(f"Stored {ingest()} records")