import csv
import os
from datetime import datetime

# CSV file name
FILE = "expenses.csv"

# CSV column names
FIELDS = ["date", "category", "description", "amount"]


# Initialize CSV file
def initialize_file():
    """Create CSV file with headers if it does not exist."""

    if not os.path.exists(FILE) or os.path.getsize(FILE) == 0:
        with open(FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


# Save expense
def save_expense(expense):
    """Save a new expense into the CSV file."""

    with open(FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(expense)

    print("\nExpense saved successfully!")


# Load expenses
def load_expenses():
    """Load all expenses from the CSV file."""

    with open(FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


# Add a new expense
def add_expense():

    print("\n========== ADD EXPENSE ==========")

    # Date validation
    while True:
        expense_date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(expense_date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Please use YYYY-MM-DD.")

    # Category
    category = input(
        "Enter category (Food/Travel/Shopping/Bills/Study/Fun): "
    ).strip()

    while not category:
        print("Category cannot be empty!")
        category = input("Enter category: ").strip()

    # Description
    description = input("Enter description: ").strip()

    while not description:
        print("Description cannot be empty!")
        description = input("Enter description: ").strip()

    # Amount validation
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount < 0:
                print("Amount cannot be negative!")
            else:
                break

        except ValueError:
            print("Please enter a valid number!")

    # Create expense dictionary
    expense = {
        "date": expense_date,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}"
    }

    save_expense(expense)


# View all expenses
def view_expenses():

    print("\n========== ALL EXPENSES ==========")

    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    print("-" * 75)
    print(
        f"{'Date':<15}"
        f"{'Category':<15}"
        f"{'Description':<25}"
        f"{'Amount':>15}"
    )
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['date']:<15}"
            f"{expense['category']:<15}"
            f"{expense['description']:<25}"
            f"{float(expense['amount']):>15.2f}"
        )

    print("-" * 75)
    print(f"Total expenses recorded: {len(expenses)}")


# Filter expenses
def filter_expenses():

    print("\n========== FILTER EXPENSES ==========")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ").strip()

    expenses = load_expenses()

    if not expenses:
        print("No expenses available!")
        return

    filtered = []

    if choice == "1":

        category = input("Enter category: ").strip().lower()

        filtered = [
            expense for expense in expenses
            if expense["category"].lower() == category
        ]

    elif choice == "2":

        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month! Use YYYY-MM format.")
            return

        filtered = [
            expense for expense in expenses
            if expense["date"][:7] == month
        ]

    else:
        print("Invalid choice!")
        return

    if not filtered:
        print("No matching expenses found!")
        return

    print("\nMatching Expenses")
    print("-" * 70)

    for expense in filtered:
        print(
            f"{expense['date']} | "
            f"{expense['category']} | "
            f"{expense['description']} | "
            f"₹{float(expense['amount']):.2f}"
        )

    print("-" * 70)
    print(f"Total matching records: {len(filtered)}")


# Expense summary
def expense_summary():

    print("\n========== EXPENSE SUMMARY ==========")

    expenses = load_expenses()

    if not expenses:
        print("No expenses available for summary!")
        return

    category_totals = {}
    grand_total = 0.0
    biggest_expense = None

    for expense in expenses:

        category = expense["category"]
        amount = float(expense["amount"])

        # Calculate category totals
        if category not in category_totals:
            category_totals[category] = 0.0

        category_totals[category] += amount

        # Calculate grand total
        grand_total += amount

        # Find biggest expense
        if biggest_expense is None or amount > float(
            biggest_expense["amount"]
        ):
            biggest_expense = expense

    print("\nCategory-wise Spending")
    print("-" * 40)

    for category, total in category_totals.items():
        print(f"{category:<20} ₹{total:.2f}")

    print("-" * 40)

    print(f"Grand Total: ₹{grand_total:.2f}")

    print("\nBiggest Single Expense")
    print("-" * 40)

    print(f"Date: {biggest_expense['date']}")
    print(f"Category: {biggest_expense['category']}")
    print(f"Description: {biggest_expense['description']}")
    print(f"Amount: ₹{float(biggest_expense['amount']):.2f}")


# Main menu
def main():

    initialize_file()

    print("\n======================================")
    print("       PERSONAL EXPENSE TRACKER")
    print("======================================")

    while True:

        print("\n--------------- MENU ----------------")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")
        print("-------------------------------------")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("\nThank you for using Personal Expense Tracker!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please enter a number between 1 and 5.")


# Run application
if __name__ == "__main__":
    main()