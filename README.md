
# SWYNEX Internship - Task 1

## Project Title
Prepare Licensed Documents and Evaluation Cases

## 1. Project Introduction
This project is a simulated Document Assistant developed
using Python. It uses fictional practice data supplied by
SWYNEX Technologies.

## 2. Tools Used
- Python
- Visual Studio Code
- CSV files
- JSON files

## 3. Input Files
- practice-data.csv
- data-dictionary.csv
- mock-input.json
- validation-template.csv

## 4. Project Implementation
The Python program performs the following operations:

1. Reads the supplied practice data.
2. Checks the required fields.
3. Creates a separate working copy.
4. Generates a document inventory.
5. Executes three validation cases.
6. Saves validation results and a test log.

## 5. Validation Results

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty input | PASS |
| T03 | Missing document ID | PASS |

## 6. Assumptions
- The supplied practice data is fictional.
- The five required field names are preserved.
- Empty required fields are treated as invalid.
- The supplied expected answers are used as reference outputs.

## 7. Limitations
- This is a simulated document assistant.
- It does not use a real AI model.
- It does not perform semantic document searches.
- Validation is limited to the three implemented test cases.

## 8. How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

   python main.py

5. Check the output folder for generated files.

## 9. Conclusion
The project demonstrates CSV processing, document
inventory creation, input validation and evaluation
using Python.
