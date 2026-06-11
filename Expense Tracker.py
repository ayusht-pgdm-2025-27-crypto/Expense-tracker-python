import json
import os
from datetime import date

FILE_NAME = "expenses.json"


# Load expenses from JSON file
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            expenses = json.load(file)
            return expenses
    else:
        return []


# Save expenses to JSON file
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Check expense mode based on amount
def check_expense_mode(amount):
    if amount > 5000:
        return "Expensive"
    elif amount >= 3000 and amount <= 5000:
        return "Moderate Expense"
    else:
        return "Affordable"


# Add new expense
def add_expense():
    expenses = load_expenses()

    title = input("Enter expense title: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    mode = check_expense_mode(amount)

    expense = {
        "title": title,
        "amount": amount,
        "category": category,
        "date": str(date.today()),
        "mode": mode
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("\nExpense added successfully!")
    print("Expense Mode:", mode)


# List all expenses
def list_expenses():
    expenses = load_expenses()

    if len(expenses) == 0:
        print("No expenses found.")
    else:
        print("\nYour Expenses:")
        print("----------------")

        for index, expense in enumerate(expenses):
            print(index + 1, ".", expense["title"])
            print("Amount:", expense["amount"])
            print("Category:", expense["category"])
            print("Date:", expense["date"])
            print("Mode:", expense["mode"])
            print("----------------")


# Delete an expense
def delete_expense():
    expenses = load_expenses()

    if len(expenses) == 0:
        print("No expenses to delete.")
        return

    list_expenses()

    expense_number = int(input("Enter expense number to delete: "))

    if expense_number > 0 and expense_number <= len(expenses):
        removed_expense = expenses.pop(expense_number - 1)
        save_expenses(expenses)
        print("Deleted expense:", removed_expense["title"])
    else:
        print("Invalid expense number.")


# Main program
while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. List Expenses")
    print("3. Delete Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        list_expenses()
    elif choice == "3":
        delete_expense()
    elif choice == "4":
        print("Thank you for using Expense Tracker.")
        break
    else:
        print("Invalid choice. Please try again.")
