
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


# Load expenses from CSV file
def load_expenses():
    expenses = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                expenses.append(row)

    return expenses


# Add a new expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Please use YYYY-MM-DD.")
        return

    category = input("Enter category: ").strip().title()

    if not category:
        print("Category cannot be empty!")
        return

    description = input("Enter description: ").strip()

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(FILE_NAME) == 0:
            writer.writerow(
                ["Date", "Category", "Description", "Amount"]
            )

        writer.writerow(
            [date, category, description, amount]
        )

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    print("\n--- ALL EXPENSES ---")

    for expense in expenses:
        print(
            f"Date: {expense['Date']} | "
            f"Category: {expense['Category']} | "
            f"Description: {expense['Description']} | "
            f"Amount: Rs. {float(expense['Amount']):.2f}"
        )


# Filter expenses by category
def filter_expenses():
    expenses = load_expenses()

    category = input("Enter category to filter: ").strip().title()

    found = False

    print("\n--- FILTERED EXPENSES ---")

    for expense in expenses:
        if expense["Category"].strip().title() == category:
            print(
                f"Date: {expense['Date']} | "
                f"Category: {expense['Category']} | "
                f"Description: {expense['Description']} | "
                f"Amount: Rs. {float(expense['Amount']):.2f}"
            )

            found = True

    if not found:
        print("No expenses found in this category!")


# Show category-wise summary
def category_summary():
    expenses = load_expenses()

    summary = {}

    for expense in expenses:
        category = expense["Category"].strip().title()
        amount = float(expense["Amount"])

        summary[category] = summary.get(category, 0) + amount

    print("\n--- CATEGORY SUMMARY ---")

    if not summary:
        print("No expenses available!")
        return

    for category, total in summary.items():
        print(f"{category}: Rs. {total:.2f}")


# Main menu
def main():
    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter Expenses")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
