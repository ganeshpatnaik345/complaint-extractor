import json
import sys

from extract import extract_info
from llm_extract import extract_with_llm
from llm_client import call_llm


def check(pred: dict, gold: dict) -> dict:
    return {
        "issue_type": pred["issue_type"] == gold["issue_type"],
        "urgency": pred["urgency"] == gold["urgency"],
        "urgency_close": abs(pred["urgency"] - gold["urgency"]) <= 1,
        "meter_no": pred["meter_no"] == gold["meter_no"],
    }


def run(path: str):
    with open(path, encoding="utf-8") as f:
        key = json.load(f)

    fields = ["issue_type", "urgency", "urgency_close", "meter_no"]
    totals = {"rules": dict.fromkeys(fields, 0), "llm": dict.fromkeys(fields, 0)}

    for i, gold in enumerate(key, 1):
        msg = gold["message"]
        preds = {"rules": extract_info(msg)}
        try:
            preds["llm"] = extract_with_llm(msg, call_llm)
        except Exception as e:
            preds["llm"] = None
            print(f"#{i} LLM FAILED: {e}")

        for name, pred in preds.items():
            if pred is None:
                continue
            result = check(pred, gold)
            for field in fields:
                totals[name][field] += result[field]
            wrong = [f for f in fields if not result[f] and f != "urgency_close"]
            if wrong:
                print(f"#{i} {name}: wrong on {wrong}\n    got={pred}\n    want="
                      f"{ {k: gold[k] for k in ('issue_type', 'urgency', 'meter_no')} }")

    n = len(key)
    print(f"\nResults for {path} ({n} messages)")
    for name in ("rules", "llm"):
        t = totals[name]
        print(f"{name:6} issue_type {t['issue_type']}/{n} | urgency exact "
              f"{t['urgency']}/{n} | urgency within 1: {t['urgency_close']}/{n} "
              f"| meter_no {t['meter_no']}/{n}")


if __name__ == "__main__":
    run(sys.argv[1])
