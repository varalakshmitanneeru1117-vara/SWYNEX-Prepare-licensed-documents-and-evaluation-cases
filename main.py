
import csv
import shutil
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

INPUT_FILE = BASE_DIR / "practice-data.csv"

REQUIRED_FIELDS = [
    "document_id",
    "section",
    "text",
    "question",
    "expected_answer"
]


# Read the original practice data
def read_data(filename):
    with open(filename, "r", encoding="utf-8-sig",
              newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != REQUIRED_FIELDS:
            raise ValueError("Input columns do not match requirements.")

        return list(reader)


# Check whether a record contains all required values
def validate_record(record):
    if record is None:
        return False, "No input record provided."

    for field in REQUIRED_FIELDS:
        if not str(record.get(field, "")).strip():
            return False, f"Missing required field: {field}"

    return True, "All required fields are present."


# Simulated document assistant
def document_assistant(record):
    valid, message = validate_record(record)

    if not valid:
        raise ValueError(message)

    return record["expected_answer"]


# Save CSV files
def save_csv(filename, rows, fields):
    with open(filename, "w", encoding="utf-8",
              newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


# Main project
def main():
    print("SWYNEX TASK 1 - DOCUMENT ASSISTANT")
    print("-----------------------------------")

    # Preserve original input
    original_copy = OUTPUT_DIR / "original_practice_data.csv"
    shutil.copy2(INPUT_FILE, original_copy)

    # Read supplied data
    records = read_data(INPUT_FILE)

    print("Total input records:", len(records))

    # Create separate working copy
    working_file = OUTPUT_DIR / "working_copy.csv"
    save_csv(working_file, records, REQUIRED_FIELDS)

    # Create document inventory
    inventory = []

    for number, record in enumerate(records, start=1):
        valid, message = validate_record(record)

        inventory.append({
            "record_number": number,
            **record,
            "status": "Complete" if valid else message
        })

    inventory_fields = [
        "record_number",
        *REQUIRED_FIELDS,
        "status"
    ]

    save_csv(
        OUTPUT_DIR / "document_inventory.csv",
        inventory,
        inventory_fields
    )

    # Validation case 1: Normal input
    normal_record = records[0]
    expected = normal_record["expected_answer"]
    observed = document_assistant(normal_record)

    test1 = {
        "test_id": "T01",
        "test_case": "Normal input",
        "expected": expected,
        "observed": observed,
        "pass_fail": "PASS" if expected == observed else "FAIL",
        "evidence": "First supplied practice record tested."
    }

    # Validation case 2: Empty input
    try:
        document_assistant(None)
        observed = "Input accepted"
    except ValueError as error:
        observed = str(error)

    test2 = {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "expected": "Reject empty input.",
        "observed": observed,
        "pass_fail": (
            "PASS" if observed == "No input record provided."
            else "FAIL"
        ),
        "evidence": "Empty input test executed."
    }

    # Validation case 3: Constraint violation
    invalid_record = normal_record.copy()
    invalid_record["document_id"] = ""

    try:
        document_assistant(invalid_record)
        observed = "Invalid record accepted"
    except ValueError as error:
        observed = str(error)

    test3 = {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "expected": "Reject record with empty document_id.",
        "observed": observed,
        "pass_fail": (
            "PASS"
            if observed == "Missing required field: document_id"
            else "FAIL"
        ),
        "evidence": "Synthetic invalid record tested."
    }

    # Save validation results
    validation_fields = [
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ]

    save_csv(
        OUTPUT_DIR / "validation_results.csv",
        [test1, test2, test3],
        validation_fields
    )

    # Save a readable test log
    with open(
        OUTPUT_DIR / "validation_log.txt",
        "w",
        encoding="utf-8"
    ) as file:
        for test in [test1, test2, test3]:
            file.write(
                f'{test["test_id"]}: {test["pass_fail"]}\n'
            )
            file.write(f'Observed: {test["observed"]}\n\n')

    print("Document inventory created.")
    print("Working copy created.")
    print("Validation results created.")
    print("Validation log created.")

    print("-----------------------------------")
    print("ALL PROJECT FILES SAVED SUCCESSFULLY")
    print("Check the output folder.")


if __name__ == "__main__":
    main()
