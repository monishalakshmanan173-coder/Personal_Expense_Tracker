import csv
from datetime import datetime
from collections import defaultdict
import os

# File settings
FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]

CATEGORIES = [
    "Food",
    "Travel",
    "Study",
    "Bills",
    "Fun"
]


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Load all expenses
def load_expenses():
    create_file()

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


# Save a new expense
def save_expense(row):
    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# Validate date
def get_valid_date():
    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Invalid date! Please use YYYY-MM-DD.")


# Add a new expense
def add_expense():
    print("\n--- ADD EXPENSE ---")

    date = get_valid_date()

    print("\nAvailable Categories:")
    for category in CATEGORIES:
        print("-", category)

    while True:
        category = input("Enter category: ").strip().title()

        if category in CATEGORIES:
            break
        else:
            print("Invalid category! Choose from the list.")

    description = input("Enter description: ").strip()

    while not description:
        print("Description cannot be empty.")
        description = input("Enter description: ").strip()

    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount < 0:
                print("Negative amounts are not allowed.")
            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}"
    }

    save_expense(expense)

    print("\nExpense added successfully!")


# Display expenses
def display_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n" + "-" * 75)
    print(f"{'DATE':<15}{'CATEGORY':<15}{'DESCRIPTION':<25}{'AMOUNT':>15}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['date']:<15}"
            f"{expense['category']:<15}"
            f"{expense['description']:<25}"
            f"{float(expense['amount']):>15.2f}"
        )

    print("-" * 75)


# View all expenses
def view_expenses():
    print("\n--- ALL EXPENSES ---")
    expenses = load_expenses()
    display_expenses(expenses)


# Filter expenses
def filter_expenses():
    expenses = load_expenses()

    print("\n--- FILTER EXPENSES ---")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ")

    if choice == "1":
        category = input("Enter category: ").strip().title()

        filtered = [
            expense for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

        display_expenses(filtered)

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")

            filtered = [
                expense for expense in expenses
                if expense["date"][:7] == month
            ]

            display_expenses(filtered)

        except ValueError:
            print("Invalid month! Use YYYY-MM.")

    else:
        print("Invalid choice!")


# Calculate category totals
def totals_by_category(expenses):
    totals = defaultdict(float)

    for expense in expenses:
        totals[expense["category"]] += float(expense["amount"])

    return dict(totals)


# Display expense summary
def expense_summary():
    expenses = load_expenses()

    print("\n--- EXPENSE SUMMARY ---")

    if not expenses:
        print("No expenses available for summary.")
        return

    totals = totals_by_category(expenses)

    print("\nCategory-wise Spending:")

    for category, total in totals.items():
        print(f"{category:<15}: Rs. {total:.2f}")

    grand_total = sum(
        float(expense["amount"]) for expense in expenses
    )

    biggest = max(
        expenses,
        key=lambda expense: float(expense["amount"])
    )

    print("\nGrand Total: Rs.", f"{grand_total:.2f}")

    print(
        "Biggest Expense:",
        biggest["description"],
        "- Rs.",
        biggest["amount"]
    )


# Main menu
def main():
    create_file()

    while True:
        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("\nThank you for using Expense Tracker!")
            print("Your expenses are saved in expenses.csv")
            break

        else:
            print("\nInvalid choice! Please select 1 to 5.")


# Start the program
if __name__ == "__main__":
    main()