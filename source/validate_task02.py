
import csv
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT / "working_data" / "practice-data.csv"
TEMPLATE_FILE = PROJECT / "working_data" / "validation-template.csv"

FIELDS = [
    "case_id",
    "reset",
    "enable",
    "input_a",
    "input_b",
    "expected_output"
]

def validate_record(record):
    # Check for missing or empty fields
    for field in FIELDS:
        if field not in record or str(record[field]).strip() == "":
            return "REJECT_MISSING_INPUT"

    # Check that all logic fields contain only 0 or 1
    logic_fields = [
        "reset", "enable", "input_a",
        "input_b", "expected_output"
    ]

    for field in logic_fields:
        if str(record[field]).strip() not in ("0", "1"):
            return "REJECT_INVALID_INPUT"

    return "ACCEPT"


def calculate_output(record):
    reset = int(record["reset"])
    enable = int(record["enable"])
    input_a = int(record["input_a"])
    input_b = int(record["input_b"])

    return str((1 - reset) & enable & input_a & input_b)


def main():
    with open(DATA_FILE, newline="", encoding="utf-8-sig") as file:
        records = list(csv.DictReader(file))

    # T01: Normal input from supplied practice data
    normal_record = next(
        record for record in records
        if record["case_id"] == "T08"
    )

    normal_status = validate_record(normal_record)
    normal_observed = (
        calculate_output(normal_record)
        if normal_status == "ACCEPT"
        else normal_status
    )

    # T02: Synthetic missing-input example
    missing_record = normal_record.copy()
    missing_record["case_id"] = "SYN_MISSING"
    missing_record["input_a"] = ""

    missing_observed = validate_record(missing_record)

    # T03: Synthetic constraint-violation example
    invalid_record = normal_record.copy()
    invalid_record["case_id"] = "SYN_INVALID"
    invalid_record["reset"] = "2"

    invalid_observed = validate_record(invalid_record)

    results = [
        {
            "test_id": "T01",
            "test_case": "Normal input",
            "expected": "1",
            "observed": normal_observed,
            "pass_fail": "PASS" if normal_observed == "1" else "FAIL",
            "evidence": "Supplied dataset record T08"
        },
        {
            "test_id": "T02",
            "test_case": "Missing or empty input",
            "expected": "REJECT_MISSING_INPUT",
            "observed": missing_observed,
            "pass_fail": "PASS" if missing_observed == "REJECT_MISSING_INPUT" else "FAIL",
            "evidence": "Synthetic example: input_a is empty"
        },
        {
            "test_id": "T03",
            "test_case": "Constraint violation",
            "expected": "REJECT_INVALID_INPUT",
            "observed": invalid_observed,
            "pass_fail": "PASS" if invalid_observed == "REJECT_INVALID_INPUT" else "FAIL",
            "evidence": "Synthetic example: reset=2"
        }
    ]

    with open(TEMPLATE_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "test_id", "test_case", "expected",
            "observed", "pass_fail", "evidence"
        ])
        writer.writeheader()
        writer.writerows(results)

    print("TASK 02 CSV VALIDATION RESULTS")
    print("--------------------------------")

    for result in results:
        print(
            f'{result["test_id"]}: '
            f'{result["test_case"]} | '
            f'Expected={result["expected"]} | '
            f'Observed={result["observed"]} | '
            f'{result["pass_fail"]}'
        )

    passed = sum(r["pass_fail"] == "PASS" for r in results)
    failed = len(results) - passed

    print("--------------------------------")
    print(f"Total Passed: {passed}")
    print(f"Total Failed: {failed}")
    print("CSV VALIDATION PASSED" if failed == 0 else "CSV VALIDATION FAILED")


if __name__ == "__main__":
    main()
