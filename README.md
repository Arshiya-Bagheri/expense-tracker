# Expense Tracker CLI

## Overview
Expense Tracker CLI is a Python-based command-line interface (CLI) application that allows users to efficiently track, manage, and summarize their personal expenses. Designed for simplicity and usability, it supports adding, deleting, listing, and summarizing expenses while storing data in a JSON file. The project demonstrates strong skills in Python programming, CLI design, file handling, unit testing, and software packaging.

## Features
- Add Expense: Quickly log your expenses with description, amount, and automatic timestamp.
- Delete Expense: Remove an expense by its ID.
- List Expenses: Display all expenses in a well-formatted table.
- Summary Reports: Get total expenses for the current month, a specific month, or overall.
- CLI Help & Start Messages: User-friendly messages and guidance.
- Persistence: Data stored in JSON file (expenses.json) for easy access and modification.
- Cross-Platform: Works on Windows, Linux, and macOS.
- Automated Testing: Fully tested with Pytest to ensure reliability.

## Inspiration

This project idea was inspired by the Roadmap.sh website, which provides curated learning paths for developers.

- [Roadmap.sh Main Site](https://roadmap.sh)
- [Expense Tracker Project Idea](https://roadmap.sh/projects/expense-tracker)

## Installation

### Prerequisites
- Python 3.10+
- Pip (Python package manager)

### Steps
1. Clone the repository:
git clone https://github.com/Arshiya-Bagheri/expense-tracker.git
cd expense-tracker

2. (Optional) Create a virtual environment:
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows

3. Install required dependencies:
pip install -r requirements.txt

## Usage

### Run CLI
python -m expense_tracker.cli

### Commands
- add : Add a new expense.
python -m expense_tracker.cli add -d "Lunch" -a 15.50

- delete : Delete an expense by ID.
python -m expense_tracker.cli delete -i 1

- list : List all expenses.
python -m expense_tracker.cli list

- summary : Show summary of expenses.
python -m expense_tracker.cli summary
python -m expense_tracker.cli summary -m 9

- start : Show welcome message.
python -m expense_tracker.cli start

- help : Show CLI commands help.
python -m expense_tracker.cli help

## Project Structure
expense-tracker/
├── expense_tracker/
│   ├── __init__.py
│   └── cli.py                # Main CLI application
├── tests/
|   ├── __init__.py
│   └── test_cli.py           # Pytest test suite
├── dist/                     # PyInstaller output (after building .exe)
├── build/                    # Temporary PyInstaller build files
├── requirements.txt          # Python dependencies
├── README.md
├── LICENCE
└── .gitignore

## Testing
- Fully automated testing is implemented using Pytest.
- Mocking is used to prevent real file I/O during tests.
- Run tests:
pytest -v

- Test coverage includes:
  - Adding expenses
  - Deleting existing and non-existing expenses
  - Listing expenses
  - Summary reports (overall and by month)
  - CLI command routing and help messages

## Packaging to Executable (.exe)
- Build a standalone executable using PyInstaller:
pyinstaller --onefile expense_tracker/cli.py
- The .exe file will be generated in the dist/ folder.

## Examples

### Adding Expenses
python -m expense_tracker.cli add -d "Coffee" -a 3.50
Output: ✅ Expense added: Coffee - $3.5

### Listing Expenses
python -m expense_tracker.cli list
Output:
📋 List of expenses:
ID  Date                 Description  Amount
1   2025-09-20 12:00     Lunch        $10.0
2   2025-09-20 12:30     Coffee       $3.5

### Summary
python -m expense_tracker.cli summary
Output:
📊 Expense Summary:
Total expenses for month 9: $13.5
Overall total: $13.5

## Release Notes
- v1.0.0: Initial release with fully functional CLI, JSON storage, and Pytest test suite.
- Future releases may include:
  - Categories for expenses
  - Export to CSV or Excel
  - Graphical reports
  - Multi-user support

## License
This project is licensed under the MIT License. See LICENSE for details.

## Author
Arshiya Bagheri

## Skills Demonstrated
- Python programming (OOP, CLI, JSON handling)
- Unit testing (Pytest, mocking)
- Software packaging (PyInstaller)
- Git & GitHub project structuring
- Documentation and README writing suitable for professional portfolio
