import sqlite3
from datetime import datetime
from models import User, Category, Transaction
from ledger import Ledger


# --- 3 Small Helpers to Catch Bad Input ---

def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a number greater than 0.")
                continue
            return value
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def get_valid_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Please enter a valid positive ID.")
                continue
            return value
        except ValueError:
            print("Invalid input! Please enter a whole number.")


def get_valid_date(prompt, date_format="%Y-%m-%d"):
    while True:
        text = input(prompt).strip()
        try:
            parsed = datetime.strptime(text, date_format)
            return parsed.strftime(date_format)
        except ValueError:
            expected = "YYYY-MM-DD" if date_format == "%Y-%m-%d" else "YYYY-MM"
            print(f"Invalid date! Please use {expected} format.")


# --- Main Interactive CLI Menu ---

def run_menu():
    ledger = Ledger()

    while True:
        print("\n===== CLI EXPENSE TRACKER =====")
        print("1. Add User")
        print("2. Add Category (with Monthly Budget)")
        print("3. Add Expense")
        print("4. Monthly Summary")
        print("5. Category-Wise Totals")
        print("6. Filter Expenses by Date Range")
        print("7. Export Expenses to CSV")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            name = input("Enter user name: ").strip()
            if not name:
                print("Name cannot be empty!")
                continue
            ledger.add_user(User(name))

        elif choice == "2":
            user_id = get_valid_int("Enter User ID: ")
            name = input("Enter category name (e.g. Food, Travel): ").strip()
            if not name:
                print("Category name cannot be empty!")
                continue
            limit = get_positive_number("Enter monthly budget limit: ")
            try:
                ledger.add_category(user_id, Category(name, limit))
            except sqlite3.IntegrityError:
                print("Error: That User ID does not exist!")

        elif choice == "3":
            user_id = get_valid_int("Enter User ID: ")
            cat_id = get_valid_int("Enter Category ID: ")
            amount = get_positive_number("Enter expense amount: ")
            date = get_valid_date("Enter date (YYYY-MM-DD): ")
            note = input("Enter note (optional): ").strip()

            txn = Transaction(date, "", amount, note)
            try:
                ledger.add_transaction(user_id, cat_id, txn)
            except sqlite3.IntegrityError:
                print("Error: Invalid User ID or Category ID!")

        elif choice == "4":
            user_id = get_valid_int("Enter User ID: ")
            month = get_valid_date("Enter month (YYYY-MM): ", "%Y-%m")
            ledger.monthly_summary(user_id, month)

        elif choice == "5":
            user_id = get_valid_int("Enter User ID: ")
            month = get_valid_date("Enter month (YYYY-MM): ", "%Y-%m")
            ledger.category_totals(user_id, month)

        elif choice == "6":
            user_id = get_valid_int("Enter User ID: ")
            start = get_valid_date("Enter start date (YYYY-MM-DD): ")
            end = get_valid_date("Enter end date (YYYY-MM-DD): ")
            if start > end:
                print("Start date cannot be after end date!")
                continue
            ledger.filter_by_date(user_id, start, end)

        elif choice == "7":
            user_id = get_valid_int("Enter User ID: ")
            filename = input("Enter CSV filename (press Enter for expenses.csv): ").strip()
            if not filename:
                filename = "expenses.csv"
            elif not filename.endswith(".csv"):
                filename += ".csv"
            ledger.export_csv(user_id, filename)

        elif choice == "8":
            print("Goodbye! Your expenses are safely saved in expenses.db.")
            break

        else:
            print("Invalid choice! Please enter a number from 1 to 8.")


run_menu()