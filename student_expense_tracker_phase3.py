"""
Student Expense Tracker - Phase 3
Gradio screen and JSON file storage.

Install Gradio:
    python -m pip install gradio

Run:
    python student_expense_tracker_phase3.py

The app saves data in student_expenses.json in the same folder.
"""

import json
import math
import gradio as gr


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

        self.expenses.append({
            "name": name,
            "category": category,
            "amount": amount
        })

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


def show_rows(tracker):
    rows = []
    if tracker is not None:
        for expense in tracker.expenses:
            rows.append([
                expense["name"],
                expense["category"],
                round(expense["amount"], 2)
            ])
    return rows


def set_daily_budget(budget, tracker):
    if tracker is None:
        tracker = ExpenseTracker()

    try:
        tracker.set_budget(budget)
        return tracker, f"Daily budget set to AED {tracker.budget:.2f}", ""
    except ValueError as error:
        return tracker, str(error), ""


def add_new_expense(name, category, amount, tracker):
    if tracker is None:
        return [], "Set your daily budget first.", ""

    try:
        tracker.add_expense(name, category, amount)
        return show_rows(tracker), "Expense added successfully.", ""
    except ValueError as error:
        return show_rows(tracker), str(error), ""


def view_summary(tracker):
    if tracker is None:
        return "Set your daily budget first."

    total = tracker.calculate_total()
    balance = tracker.calculate_balance()

    if balance < 0:
        status = "Budget exceeded."
    else:
        status = "Within daily budget."

    return (
        "### Daily Summary\n"
        f"- **Daily Budget:** AED {tracker.budget:.2f}\n"
        f"- **Total Spent:** AED {total:.2f}\n"
        f"- **Remaining Balance:** AED {balance:.2f}\n"
        f"- **Status:** {status}"
    )


def save_record(tracker):
    if tracker is None:
        return "Set your daily budget and add expenses first."
    try:
        tracker.save_expenses()
        return "Expenses saved successfully to student_expenses.json."
    except OSError:
        return "The file could not be saved."


def load_record():
    tracker = ExpenseTracker()
    try:
        tracker.load_expenses()
        return tracker, show_rows(tracker), "Saved expenses loaded successfully.", view_summary(tracker)
    except FileNotFoundError:
        return None, [], "No saved file found. Add expenses and save first.", ""


with gr.Blocks(title="Student Expense Tracker") as app:
    gr.Markdown("# Student Expense Tracker")
    gr.Markdown("Record your daily spending and check your remaining budget.")

    current_tracker = gr.State(None)

    gr.Markdown("## 1. Set Daily Budget")
    budget_input = gr.Textbox(label="Daily Budget (AED)", placeholder="Example: 150")
    budget_button = gr.Button("Set Budget")

    gr.Markdown("## 2. Add an Expense")
    expense_name = gr.Textbox(label="Expense Name", placeholder="Example: Sandwich")
    category_input = gr.Dropdown(
        choices=["Food", "Transport", "Shopping", "Entertainment", "Education", "Other"],
        label="Category"
    )
    amount_input = gr.Textbox(label="Amount (AED)", placeholder="Example: 25")
    add_button = gr.Button("Add Expense")

    status = gr.Textbox(label="Status", interactive=False)
    expense_table = gr.Dataframe(
        headers=["Expense", "Category", "Amount (AED)"],
        datatype=["str", "str", "number"],
        row_count=(0, "dynamic"),
        col_count=(3, "fixed"),
        label="Expense History",
        interactive=False
    )

    gr.Markdown("## 3. Summary and File Storage")
    summary = gr.Markdown()
    summary_button = gr.Button("View Summary")
    save_button = gr.Button("Save Expenses")
    load_button = gr.Button("Load Saved Expenses")

    budget_button.click(
        set_daily_budget,
        inputs=[budget_input, current_tracker],
        outputs=[current_tracker, status, summary]
    )
    add_button.click(
        add_new_expense,
        inputs=[expense_name, category_input, amount_input, current_tracker],
        outputs=[expense_table, status, summary]
    )
    summary_button.click(
        view_summary,
        inputs=[current_tracker],
        outputs=[summary]
    )
    save_button.click(
        save_record,
        inputs=[current_tracker],
        outputs=[status]
    )
    load_button.click(
        load_record,
        inputs=[],
        outputs=[current_tracker, expense_table, status, summary]
    )


if __name__ == "__main__":
    app.launch()
