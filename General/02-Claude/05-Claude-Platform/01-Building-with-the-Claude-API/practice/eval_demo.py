"""Lesson 02: score frozen predictions against a labeled JSONL dataset."""

import argparse
import json
from pathlib import Path

from messages_demo import parse_classification


DATA = Path(__file__).with_name("data")


def load_jsonl(path: Path) -> dict:
    records = {}
    with path.open(encoding="utf-8") as source:
        for line in source:
            if not line.strip():
                continue
            record = json.loads(line)
            case_id = record["id"]
            if case_id in records:
                raise ValueError(f"Duplicate case ID: {case_id}")
            records[case_id] = record
    return records


def grade(case: dict, response: str) -> str:
    try:
        result = parse_classification(response)
    except ValueError:
        return "schema"
    if result["label"] != case["expected_label"]:
        return "label"
    evidence = result["evidence"]
    if not case["ticket"].strip():
        return "pass" if evidence == "" else "evidence"
    if not evidence.strip() or evidence not in case["ticket"]:
        return "evidence"
    if not any(fragment in evidence for fragment in case["evidence_fragments"]):
        return "evidence"
    return "pass"


def evaluate(cases: dict, predictions: dict) -> dict[str, str]:
    if cases.keys() != predictions.keys():
        missing = sorted(cases.keys() - predictions.keys())
        extra = sorted(predictions.keys() - cases.keys())
        raise ValueError(f"Prediction IDs do not match: missing={missing}, extra={extra}")
    return {case_id: grade(case, predictions[case_id]["response"]) for case_id, case in cases.items()}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--predictions", type=Path, default=DATA / "mock_predictions.jsonl")
    parser.add_argument("--require-all-pass", action="store_true")
    args = parser.parse_args()
    results = evaluate(load_jsonl(DATA / "eval_cases.jsonl"), load_jsonl(args.predictions))
    for case_id, status in results.items():
        print(f"{case_id} {'PASS' if status == 'pass' else f'FAIL ({status})'}")
    total_passed = sum(status == "pass" for status in results.values())
    print(f"Passed: {total_passed}/{len(results)}")
    if args.require_all_pass and total_passed != len(results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
