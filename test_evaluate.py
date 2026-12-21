import argparse
import json

import pytest

import evaluate
from llm_client import MODEL


def test_runs_save_results_and_count_llm_failures_as_wrong(
    tmp_path, monkeypatch, capsys
):
    key_path = tmp_path / "key.json"
    key_path.write_text(
        json.dumps(
            [
                {
                    "message": "Meter 48122 has a blank display",
                    "issue_type": "meter",
                    "urgency": 3,
                    "meter_no": "48122",
                },
                {
                    "message": "Thanks, the bill is corrected",
                    "issue_type": "billing",
                    "urgency": 1,
                    "meter_no": None,
                },
            ]
        ),
        encoding="utf-8",
    )

    def failed_llm(message, call_llm):
        raise RuntimeError("offline")

    monkeypatch.setattr(evaluate, "extract_with_llm", failed_llm)
    output_dir = tmp_path / "runs"
    output_paths = evaluate.run(key_path, runs=2, output_dir=output_dir)

    assert len(output_paths) == 2
    for output_path in output_paths:
        report = json.loads(output_path.read_text(encoding="utf-8"))
        assert report["model"] == MODEL
        assert report["message_count"] == 2
        assert report["scores"]["rules"]["all_correct"] == 2
        assert report["scores"]["llm"] == {
            "issue_type": 0,
            "urgency": 0,
            "meter_no": 0,
            "all_correct": 0,
        }
        assert all(
            not result["llm"]["all_correct"]
            and all(not correct for correct in result["llm"]["checks"].values())
            for result in report["messages"]
        )
        assert all(result["llm"]["error"] == "RuntimeError: offline"
                   for result in report["messages"])

    output = capsys.readouterr().out
    assert f"Model: {MODEL}" in output
    assert "Date: " in output
    assert output.count("LLM FAILED: RuntimeError: offline") == 4


def test_run_count_must_be_positive():
    with pytest.raises(ValueError, match="at least 1"):
        evaluate.run("unused.json", runs=0)


def test_positive_int_argument():
    assert evaluate.positive_int("3") == 3
    with pytest.raises(argparse.ArgumentTypeError):
        evaluate.positive_int("0")
