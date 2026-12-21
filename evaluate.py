import argparse
import json
from datetime import datetime
from pathlib import Path

from extract import extract_info
from llm_extract import extract_with_llm
from llm_client import MODEL, call_llm


FIELDS = ("issue_type", "urgency", "meter_no")
RUNS_DIR = Path("runs")


def check(pred: dict, gold: dict) -> dict[str, bool]:
    return {field: pred[field] == gold[field] for field in FIELDS}


def run(path: str | Path, runs: int = 1,
        output_dir: str | Path | None = None) -> list[Path]:
    if runs < 1:
        raise ValueError("runs must be at least 1")

    with open(path, encoding="utf-8") as f:
        key = json.load(f)
    if not isinstance(key, list) or not key:
        raise ValueError("Evaluation key must be a non-empty JSON array")

    save_dir = Path(output_dir) if output_dir is not None else RUNS_DIR
    save_dir.mkdir(parents=True, exist_ok=True)
    saved_files = []

    for run_number in range(1, runs + 1):
        evaluated_at = datetime.now().astimezone()
        totals = {
            system: {field: 0 for field in (*FIELDS, "all_correct")}
            for system in ("rules", "llm")
        }
        message_results = []

        print(f"\nModel: {MODEL}")
        print(f"Date: {evaluated_at.date().isoformat()} | run {run_number}/{runs}")

        for index, gold in enumerate(key, 1):
            message = gold["message"]
            predictions = {"rules": extract_info(message)}
            llm_error = None
            try:
                predictions["llm"] = extract_with_llm(message, call_llm)
            except Exception as error:
                predictions["llm"] = None
                llm_error = f"{type(error).__name__}: {error}"
                print(f"#{index} LLM FAILED: {llm_error}")

            result = {"index": index, "message": message, "gold": gold}
            for system, prediction in predictions.items():
                if prediction is None:
                    checks = {field: False for field in FIELDS}
                    all_correct = False
                else:
                    checks = check(prediction, gold)
                    all_correct = all(checks.values())
                    wrong = [field for field, correct in checks.items() if not correct]
                    if wrong:
                        print(
                            f"#{index} {system}: wrong on {wrong}\n"
                            f"    got={prediction}\n"
                            f"    want={ {field: gold[field] for field in FIELDS} }"
                        )

                for field, correct in checks.items():
                    totals[system][field] += int(correct)
                totals[system]["all_correct"] += int(all_correct)
                result[system] = {
                    "prediction": prediction,
                    "checks": checks,
                    "all_correct": all_correct,
                }
                if system == "llm":
                    result[system]["error"] = llm_error
            message_results.append(result)

        print(f"\nResults for {path} ({len(key)} messages)")
        for system in ("rules", "llm"):
            score = totals[system]
            print(
                f"{system:6} issue_type {score['issue_type']}/{len(key)} | "
                f"urgency exact {score['urgency']}/{len(key)} | "
                f"meter_no {score['meter_no']}/{len(key)} | "
                f"all fields {score['all_correct']}/{len(key)}"
            )

        file_stamp = evaluated_at.strftime("%Y%m%dT%H%M%S%f%z")
        output_path = save_dir / (
            f"{Path(path).stem}_{file_stamp}_run{run_number}.json"
        )
        report = {
            "dataset": str(path),
            "model": MODEL,
            "evaluated_at": evaluated_at.isoformat(),
            "run_number": run_number,
            "run_count": runs,
            "message_count": len(key),
            "scores": totals,
            "messages": message_results,
        }
        with output_path.open("w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"Saved: {output_path}")
        saved_files.append(output_path)

    return saved_files


def positive_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("must be an integer") from error
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return number


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Score rules and LLM extraction")
    parser.add_argument("path", help="Path to a labeled JSON evaluation key")
    parser.add_argument("--runs", type=positive_int, default=1)
    args = parser.parse_args(argv)
    run(args.path, runs=args.runs)


if __name__ == "__main__":
    main()
