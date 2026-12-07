"""
Student Expense Tracker - Phase 2
Simple command-line Python program.

Run:
    python student_expense_tracker_phase2.py
"""

import json
import math


class ExpenseTracker:
    def __init__(self):
        self.budget = 0.0
        self.expenses = []
        self.categories = ("Food", "Transport", "Shopping",
                           "Entertainment", "Education", "Other")

    def set_budget(self, amount):
        try:
            amount = float(amount)
        except (ValueError, TypeError):
            raise ValueError("Enter a valid budget greater than zero.")

        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Enter a valid budget greater than zero.")

        self.budget = amount

    def add_expense(self, name, category, amount):
        name = name.strip()
        if name == "":
            raise ValueError("Enter an expense name.")

        if category not in self.categories:
            raise ValueError("Select a valid category.")

        try:
            amount = float(amount)
        except (ValueError, TypeError):
            raise ValueError("Enter a valid expense amount greater than zero.")

        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Enter a valid expense amount greater than zero.")

        expense = {
            "name": name,
            "category": category,
            "amount": amount
        }
        self.expenses.append(expense)

    def calculate_total(self):
        total = 0
        for expense in self.expenses:
            total += expense["amount"]
        return total

    def calculate_balance(self):
        return self.budget - self.calculate_total()

    def save_expenses(self, filename="student_expenses.json"):
        data = {
            "budget": self.budget,
            "expenses": self.expenses
        }
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

    def load_expenses(self, filename="student_expenses.json"):
        with open(filename, "r") as file:
            data = json.load(file)
        self.budget = data["budget"]
        self.expenses = data["expenses"]


def display_summary(tracker):
    print("\n------ EXPENSE SUMMARY ------")
    for expense in tracker.expenses:
        print(expense["name"], "-", expense["category"],
              "- AED", format(expense["amount"], ".2f"))

    total = tracker.calculate_total()
    balance = tracker.calculate_balance()

    print("-----------------------------")
    print("Daily Budget: AED", format(tracker.budget, ".2f"))
    print("Total Spent: AED", format(total, ".2f"))
    print("Remaining Balance: AED", format(balance, ".2f"))

    if balance < 0:
        print("Status: Budget exceeded.")
    else:
        print("Status: Within daily budget.")


def main():
    tracker = ExpenseTracker()
    print("STUDENT EXPENSE TRACKER")

    # Ask for a valid daily budget.
    while True:
        try:
            budget = input("Enter daily budget (AED): ")
            tracker.set_budget(budget)
            break
        except ValueError as error:
            print("Error:", error)

    # Add one or more expenses.
    while True:
        name = input("\nExpense name: ")
        print("Categories: Food, Transport, Shopping, Entertainment, Education, Other")
        category = input("Category: ").strip().title()
        amount = input("Amount (AED): ")

        try:
            tracker.add_expense(name, category, amount)
            print("Expense added successfully.")
        except ValueError as error:
            print("Error:", error)
            print("Please enter the expense details again.")
            continue

        display_summary(tracker)

        another = input("\nAdd another expense? (yes/no): ")
        if another.strip().lower() != "yes":
            break

    tracker.save_expenses()
    print("\nExpenses saved successfully to student_expenses.json.")


if __name__ == "__main__":
    main()
