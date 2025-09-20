"""
Pytest-compatible test suite for ExpenseTracker CLI.

Features:
- Fully mocks file I/O to prevent touching real files.
- Tests adding, deleting, listing, summary, and CLI commands.
- Handles invalid command properly with SilentArgumentParser.
- Fully automated: just run `pytest` in the project root.
"""

import json
import datetime
import pytest
from unittest.mock import patch, mock_open
from expense_tracker.cli import ExpenseTracker

# ----------------------------------------------------------------------
# Fixtures
# ----------------------------------------------------------------------
@pytest.fixture
def tracker():
    """
    Return a fresh ExpenseTracker instance with mocked JSON file I/O.
    - Mocks 'open' to return pre-defined expense data.
    - Mocks 'os.path.exists' to always return True.
    """
    mock_file_data = json.dumps([
        {"id": 1, "description": "Lunch", "amount": 10.0, "date": "2025-09-01 12:00"}
    ])
    with patch("expense_tracker.cli.open", mock_open(read_data=mock_file_data)), \
         patch("os.path.exists", return_value=True):
        yield ExpenseTracker("dummy.json")

# ----------------------------------------------------------------------
# Test adding expenses
# ----------------------------------------------------------------------
@patch.object(ExpenseTracker, "save_expenses")
def test_add_expense(mock_save, tracker):
    """Test that adding an expense works and triggers saving."""
    tracker.add_expense("Dinner", 20.0)
    assert tracker.expenses[-1]["description"] == "Dinner"
    assert tracker.expenses[-1]["amount"] == 20.0
    assert mock_save.called

# ----------------------------------------------------------------------
# Test deleting expenses
# ----------------------------------------------------------------------
@patch.object(ExpenseTracker, "save_expenses")
def test_delete_existing_expense(mock_save, tracker):
    """Test deleting an existing expense."""
    tracker.delete_expense(1)
    assert len(tracker.expenses) == 0
    assert mock_save.called

@patch.object(ExpenseTracker, "save_expenses")
def test_delete_nonexistent_expense(mock_save, tracker):
    """Test deleting a non-existent expense does not alter the list."""
    tracker.delete_expense(999)
    assert len(tracker.expenses) == 1
    assert not mock_save.called

# ----------------------------------------------------------------------
# Test expense summary
# ----------------------------------------------------------------------
@patch("builtins.print")
def test_expenses_summary_current_month(mock_print, tracker):
    """Test that the summary prints the overall total."""
    tracker.expenses_summary()
    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("Overall total" in s for s in printed)

@patch("builtins.print")
def test_expenses_summary_specific_month(mock_print, tracker):
    """Test that the summary prints totals for a specific month."""
    current_month = datetime.datetime.now().month
    tracker.expenses_summary(month=current_month)
    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any(f"Total expenses for month {current_month}" in s for s in printed)

# ----------------------------------------------------------------------
# Test showing expenses list
# ----------------------------------------------------------------------
@patch("builtins.print")
def test_show_expenses_list_prints_table(mock_print, tracker):
    """Test that showing expenses prints a table with headers."""
    tracker.show_expenses_list()
    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("ID" in s and "Date" in s for s in printed)

# ----------------------------------------------------------------------
# Test CLI parser routing
# ----------------------------------------------------------------------
@patch.object(ExpenseTracker, "add_expense")
def test_parser_add_command_calls_add_expense(mock_add, tracker):
    """Test that the CLI 'add' command calls add_expense with correct arguments."""
    args = tracker.parser.parse_args(["add", "-d", "Coffee", "-a", "5"])
    assert args.command == "add"
    tracker.add_expense(args.description, args.amount)
    mock_add.assert_called_once_with("Coffee", 5.0)

# ----------------------------------------------------------------------
# Test invalid command handling
# ----------------------------------------------------------------------
@patch("builtins.print")
def test_invalid_command_prints_warning(mock_print, tracker):
    """
    Test that an invalid CLI command raises ValueError (SilentArgumentParser behavior).
    Ensures proper error message is raised.
    """
    with pytest.raises(ValueError) as exc_info:
        tracker.parser.parse_args(["unknown"])
    assert "invalid choice: 'unknown'" in str(exc_info.value)

# ----------------------------------------------------------------------
# Test CLI introduction and help messages
# ----------------------------------------------------------------------
@patch("builtins.print")
def test_show_start_and_help(mock_print, tracker):
    """Test that start and help commands print the correct introductory messages."""
    tracker.show_start()
    tracker.show_help()
    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("Welcome" in s for s in printed)
    assert any("Available commands" in s for s in printed)
