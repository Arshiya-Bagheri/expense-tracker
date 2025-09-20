import os
import json
import argparse
import datetime
import shlex


class SilentArgumentParser(argparse.ArgumentParser):
    """Custom parser that suppresses default argparse error messages."""
    def error(self, message):
        raise ValueError(message)  # Raise exception instead of printing usage


class ExpenseTracker:
    """
    ExpenseTracker CLI
    ------------------
    A command-line application to track daily expenses. 
    Features include:
        - Add expenses with description and amount
        - List all expenses in tabular format
        - Show total and monthly expense summaries
        - Delete expenses by ID
        - Interactive CLI with commands like help, start, quit

    Expenses are stored persistently in a JSON file.
    """

    def __init__(self, filename="expenses.json"):
        """
        Initialize the ExpenseTracker.
        - Loads expenses from the JSON file (creates one if missing).
        - Builds the CLI parser for command handling.
        
        :param filename: JSON file to store expenses (default: expenses.json)
        """
        self.filename = filename
        self.expenses = self.load_expenses()
        self.parser = self._build_parser()

    # ------------------------------------------------------------------
    # COMMAND PARSER
    # ------------------------------------------------------------------
    def _build_parser(self):
        """
        Build the CLI command parser using argparse.

        Commands:
            - add: Add a new expense (-d desc, -a amount)
            - list: List all expenses
            - summary: Show total or monthly summary (-m month)
            - delete: Delete expense by ID (-i id)
            - help: Show help message
            - start: Show introduction
        """
        parser = SilentArgumentParser(prog="expense-tracker", add_help=False)
        subparsers = parser.add_subparsers(dest="command")

        # add command
        add_parser = subparsers.add_parser("add")
        add_parser.add_argument("-d", "--description", required=True)
        add_parser.add_argument("-a", "--amount", type=float, required=True)

        # list command
        subparsers.add_parser("list")

        # summary command
        summary_parser = subparsers.add_parser("summary")
        summary_parser.add_argument("-m", "--month", type=int)

        # delete command
        delete_parser = subparsers.add_parser("delete")
        delete_parser.add_argument("-i", "--id", type=int, required=True)

        # help and start commands
        subparsers.add_parser("help")
        subparsers.add_parser("start")

        return parser
    
    # ------------------------------------------------------------------
    # FILE HANDLING
    # ------------------------------------------------------------------
    def load_expenses(self):
        """
        Load expenses from the JSON file.
        - If the file does not exist, create an empty one.
        - If the file is corrupted, reset it to empty.

        :return: List of expenses (each expense is a dict)
        """
        if not os.path.exists(self.filename):
            print(f"[INFO] {self.filename} not found. Creating a new one.")
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump([], f, indent=4)
            return []

        with open(self.filename, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                print(f"[WARN] {self.filename} is corrupted. Resetting.")
                with open(self.filename, "w", encoding="utf-8") as f:
                    json.dump([], f, indent=4)
                return []

    def save_expenses(self):
        """
        Save the current list of expenses back to the JSON file.
        """
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self.expenses, f, indent=4)

    # ------------------------------------------------------------------
    # COMMAND IMPLEMENTATIONS
    # ------------------------------------------------------------------
    def show_start(self):
        """Show the CLI introduction message."""
        print("\n💰 Welcome to Expense Tracker CLI!")
        print("Track your daily expenses directly from the terminal.\n")

        print("👉 Available commands:")
        print("  add     - Add a new expense (e.g. add -d Lunch -a 20)")
        print("  list    - Show all expenses")
        print("  summary - Show total or monthly summary (use -m for month)")
        print("  delete  - Delete an expense by ID")
        print("  help    - Show this help message")
        print("  quit    - Exit the program\n")

        print("Type a command to get started. Example:")
        print("  expense-tracker> add -d Coffee -a 5\n")

    def show_help(self):
        """Display available commands with usage information."""
        print("\n👉 Available commands:")
        print("  add -d <desc> -a <amount>   Add a new expense")
        print("  list                        List all expenses")
        print("  summary [-m <month>]        Show total (or monthly) summary")
        print("  delete -i <id>              Delete an expense by ID")
        print("  help                        Show this help message")
        print("  start                       Show the CLI introduction")
        print("  quit / exit                 Exit the program\n")
    
    def add_expense(self, description, amount):
        """
        Add a new expense to the list and save it.
        
        :param description: Description of the expense
        :param amount: Amount spent (float)
        """
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

        expense_id = self.expenses[-1]["id"] + 1 if self.expenses else 1
        new_expense = {
            "id": expense_id,
            "description": description,
            "amount": amount,
            "date": now
        }
        self.expenses.append(new_expense)
        self.save_expenses()
        print(f"✅ Added expense: {description} - ${amount:.2f}")
    
    def expenses_summary(self, month=None):
        """
        Show expense summary (monthly and overall).

        :param month: Month number (1-12) to filter summary. 
                      If None, use current month.
        """
        total = 0.0
        monthly_total = 0.0
        current_month = datetime.datetime.now().month

        for exp in self.expenses:
            total += exp["amount"]
            exp_date = datetime.datetime.strptime(exp["date"], "%Y-%m-%d %H:%M")
            if month and exp_date.month == month:
                monthly_total += exp["amount"]
            elif not month and exp_date.month == current_month:
                monthly_total += exp["amount"]

        if month:
            print(f"📊 Total expenses for month {month}: ${monthly_total:.2f}")
        else:
            print(f"📊 Total expenses for current month: ${monthly_total:.2f}")
        
        print(f"{'📈 Overall total:':<25} ${total:.2f}")
    
    def delete_expense(self, id):
        """
        Delete an expense by ID.

        :param id: Expense ID to delete
        """
        before = len(self.expenses)
        self.expenses = [e for e in self.expenses if e["id"] != id]
        if len(self.expenses) < before:
            self.save_expenses()
            print(f"🗑️ Deleted expense with ID: {id}")
        else:
            print(f"⚠️ No expense found with ID: {id}")
    
    def show_expenses_list(self):
        """
        Display all stored expenses in a tabular format.
        Shows ID, Date, Amount, and Description.
        """
        if not self.expenses:
            print("📋 No expenses found.")
            return

        print("📋 List of expenses:\n")
        print(f"{'ID':<4} {'Date':<20} {'Amount':<12} {'Description':<30}")
        print("-" * 80)

        for exp in self.expenses:
            amount_str = f"${exp['amount']:.2f}"
            print(f"{exp['id']:<4} {exp['date']:<20} {amount_str:<12} {exp['description']:<30}")

    # ------------------------------------------------------------------
    # INTERACTIVE CLI LOOP
    # ------------------------------------------------------------------
    def run(self):
        """
        Run the interactive CLI loop.
        Accepts user input, parses commands, and executes corresponding methods.
        """
        self.show_start()

        while True:
            try:
                user_input = input("expense-tracker> ").strip()
            except (KeyboardInterrupt, EOFError):
                print("\nExiting Expense Tracker CLI. Bye! 👋")
                break
            
            if not user_input:
                continue
            if user_input.lower() in ("exit", "quit"):
                print("Goodbye! 👋")
                break

            try:
                args = self.parser.parse_args(shlex.split(user_input))
            except (SystemExit, ValueError):
                # Catch both argparse exit and our custom error
                print("⚠️ Invalid command or arguments. Type 'help' to see commands.")
                continue
                        
            # Command routing
            if args.command == "add":
                self.add_expense(args.description, args.amount)
            elif args.command == "list":
                self.show_expenses_list()
            elif args.command == "summary":
                self.expenses_summary(args.month)
            elif args.command == "delete":
                self.delete_expense(args.id)
            elif args.command == "help":
                self.show_help()
            elif args.command == "start":
                self.show_start()
            else:
                print("❌ Unknown command. Type 'help' for available commands.")


if __name__ == "__main__":
    cli = ExpenseTracker()
    cli.run()
