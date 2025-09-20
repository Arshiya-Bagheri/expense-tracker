"""
Expense Tracker Package Initialization
---------------------------------------
Provides application metadata, versioning, and standardized error codes/messages
for the Expense Tracker CLI.
"""

__app_name__ = "expense-tracker"
__version__ = "1.0.0"
__author__ = "Arshiya Bagheri"
__author_email__ = "arshiyabagheri7@gmail.com"
__description__ = "A simple command-line expense tracker to manage your expenses."
__license__ = "MIT"

# Exit codes
(
    SUCCESS,
    DIR_ERROR,
    FILE_ERROR,
    DB_READ_ERROR,
    DB_WRITE_ERROR,
    JSON_ERROR,
    ID_ERROR,
) = range(7)

ERRORS = {
    DIR_ERROR: "Configuration directory error",
    FILE_ERROR: "Configuration file error",
    DB_READ_ERROR: "Database read error",
    DB_WRITE_ERROR: "Database write error",
    JSON_ERROR: "Invalid JSON format",
    ID_ERROR: "Expense ID not found",
}

__all__ = [
    "__app_name__",
    "__version__",
    "__author__",
    "__author_email__",
    "__description__",
    "__license__",
    "SUCCESS",
    "DIR_ERROR",
    "FILE_ERROR",
    "DB_READ_ERROR",
    "DB_WRITE_ERROR",
    "JSON_ERROR",
    "ID_ERROR",
    "ERRORS",
]
