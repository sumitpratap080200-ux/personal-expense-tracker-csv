"""
Personal Expense Tracker with CSV
Project 03 - Python Programming

Run:
    python main.py

The program stores expenses in expenses.csv in the same folder.
"""

import csv
from datetime import datetime
from pathlib import Path
from collections import defaultdict

FILE = Path(__file__).with_name("expenses.csv")
FIELDS = ["date", "category", "description", "amount"]


def ensure_file():
    """Create the CSV file with its header if it does not exist."""
    if not FILE.exists():
        with FILE.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


def load_expenses():
    """Load and return all saved expenses from the CSV file."""
    ensure_file()
    with FILE.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_expense(row):
    """Append one validated expense to the CSV file."""
    ensure_file()
    with FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


def validate_date(value):
    """Accept only dates in YYYY-MM-DD format."""
    try:
        parsed = datetime.strptime(value.strip(), "%Y-%m-%d")
        if parsed.strftime("%Y-%m-%d") != value.strip():
            raise ValueError
        return value.strip()
    except ValueError:
        raise ValueError("Date must be valid and use YYYY-MM-DD format.")


def validate_amount(value):
    """Accept numeric amounts greater than zero."""
    try:
        amount = float(value)
    except ValueError:
        raise ValueError("Amount must be a valid number.")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return amount


def add_expense():
    print("\n--- Add Expense ---")
    while True:
        try:
            date = validate_date(input("Date (YYYY-MM-DD): "))
            break
        except ValueError as error:
            print(f"Invalid date: {error}")

    category = input("Category (e.g. Food, Travel, Study, Bills, Fun): ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Category: ").strip()

    description = input("Description: ").strip()
    while not description:
        print("Description cannot be empty.")
        description = input("Description: ").strip()

    while True:
        try:
            amount = validate_amount(input("Amount (INR): ").strip())
            break
        except ValueError as error:
            print(f"Invalid amount: {error}")

    row = {
        "date": date,
        "category": category.title(),
        "description": description,
        "amount": f"{amount:.2f}",
    }
    save_expense(row)
    print("Expense saved successfully.")


def print_expenses(rows):
    if not rows:
        print("\nNo expenses found.")
        return

    print("\n" + "-" * 82)
    print(f"{'DATE':<13}{'CATEGORY':<16}{'DESCRIPTION':<31}{'AMOUNT (INR)':>18}")
    print("-" * 82)
    for row in rows:
        print(
            f"{row['date']:<13}"
            f"{row['category'][:15]:<16}"
            f"{row['description'][:30]:<31}"
            f"{float(row['amount']):>18.2f}"
        )
    print("-" * 82)
    print(f"{'Number of expenses: ' + str(len(rows)):>62}")


def view_all():
    print("\n--- All Expenses ---")
    print_expenses(load_expenses())


def filter_expenses():
    rows = load_expenses()
    if not rows:
        print("\nNo expenses available to filter.")
        return

    print("\n--- Filter Expenses ---")
    print("1. Filter by category")
    print("2. Filter by month")
    choice = input("Choose filter (1-2): ").strip()

    if choice == "1":
        category = input("Enter category: ").strip().casefold()
        filtered = [r for r in rows if r["category"].casefold() == category]
    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()
        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month. Use YYYY-MM, for example 2026-11.")
            return
        filtered = [r for r in rows if r["date"][:7] == month]
    else:
        print("Invalid filter choice.")
        return

    print_expenses(filtered)


def show_summary():
    rows = load_expenses()
    if not rows:
        print("\nNo expenses available for summary.")
        return

    totals = defaultdict(float)
    for row in rows:
        totals[row["category"]] += float(row["amount"])

    grand_total = sum(totals.values())
    biggest = max(rows, key=lambda item: float(item["amount"]))

    print("\n--- Expense Summary ---")
    print(f"{'CATEGORY':<25}{'TOTAL (INR)':>18}")
    print("-" * 43)
    for category, total in sorted(totals.items()):
        print(f"{category:<25}{total:>18.2f}")
    print("-" * 43)
    print(f"{'Grand Total':<25}{grand_total:>18.2f}")
    print(
        "\nBiggest single expense: "
        f"INR {float(biggest['amount']):.2f} - "
        f"{biggest['description']} ({biggest['category']}, {biggest['date']})"
    )


def main():
    ensure_file()
    print("=" * 48)
    print("       PERSONAL EXPENSE TRACKER")
    print("=" * 48)

    while True:
        print("\nMAIN MENU")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            print("Thank you for using Personal Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
