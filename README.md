# Student Everyday Expense Tracker

**Symbiosis International University, Dubai — Python Programming CA-4 Final Project**

- **Student Name:** Manha Munazza
- **PRN Number:** `26030321037`
- **Instructor:** Dr. C. Komathi Jeyakaran
- **Repository:** https://github.com/codermanha/expense-tracker

---

## Overview

The **Student Everyday Expense Tracker** is a simple Python application designed to help students manage their daily spending in AED. Users can set a daily budget, record expenses by category, calculate total spending, check their remaining balance (or see if the budget is exceeded), and save/load records using JSON storage.

### Key Features

- **Set Daily Budget:** Validates and stores a positive numeric daily budget in AED (`set_budget()`).
- **Add Expenses:** Records expense name, category (`Food`, `Transport`, `Shopping`, `Entertainment`, `Education`, `Other`), and positive numeric amount (`add_expense()`).
- **Calculate Total & Balance:** Sums recorded expenses (`calculate_total()`) and computes the remaining balance (`calculate_balance()`), alerting if the daily budget is exceeded.
- **Persistent JSON Storage:** Saves and retrieves the budget and expense history via `save_expenses()` and `load_expenses()` (`student_expenses.json`).
- **CLI & Web Interface:** Command-line interface in Phase 2 (`student_expense_tracker_phase2.py`) and Gradio web interface in Phase 3 (`student_expense_tracker_phase3.py`).

---

## Repository Contents

| File | Description |
| --- | --- |
| `Phase_1_Problem_Statement_and_Requirements.docx` | Phase 1 problem statement, feature plan, algorithm, and expected outcome |
| `Phase_2_Implementation_and_Testing.docx` | Phase 2 implementation details, test log, and run instructions |
| `student_expense_tracker_phase2.py` | Phase 2 command-line Python implementation (`ExpenseTracker` class & CLI) |
| `Phase_3_Gradio_Application_and_File_Storage.docx` | Phase 3 Gradio interface documentation, JSON storage guide, and screenshots |
| `student_expense_tracker_phase3.py` | Phase 3 Gradio web application with JSON save/load functionality |
| `student_expenses.json` | Sample saved expense record matching the Phase 2/3 test case |
| `Phase_4_Final_Report.docx` | Phase 4 final project report with test evidence, findings, and appendices |
| `README.md` | Project overview, setup requirements, and run/retrieve instructions |

---

## Requirements

- **Python 3**
- **Gradio** (required for the Phase 3 web interface):

```bash
python -m pip install gradio
```

---

## How to Run

### Phase 2 — Command-Line Application

1. Open a terminal or Command Prompt in the repository folder.
2. Run:

   ```bash
   python student_expense_tracker_phase2.py
   ```

3. Enter a valid daily budget in AED, then enter each expense name, category (`Food`, `Transport`, `Shopping`, `Entertainment`, `Education`, `Other`), and amount.
4. Type `yes` to add another expense or `no` to finish and save the records to `student_expenses.json`.

### Phase 3 — Gradio Web Interface & Save/Retrieve Workflow

> **Note:** Run from the repository folder so `student_expense_tracker_phase3.py` and `student_expenses.json` are in the same directory.

1. Install Gradio if not already installed:

   ```bash
   python -m pip install gradio
   ```

2. Start the Gradio app:

   ```bash
   python student_expense_tracker_phase3.py
   ```

3. Open the local URL printed in the terminal (typically `http://127.0.0.1:7860`).
4. Enter a daily budget and click **Set Budget**, then add an expense and click **Add Expense**.
5. Click **View Summary** to inspect total spending and remaining balance, and click **Save Expenses** to write to `student_expenses.json`.
6. **To retrieve saved data after restart:** Stop the app with `Ctrl+C`, run `python student_expense_tracker_phase3.py` again, and click **Load Saved Expenses** to restore the budget and expense history.

---

## Sample Saved Record (`student_expenses.json`)

```json
{
    "budget": 150.0,
    "expenses": [
        {
            "name": "KFC Meal",
            "category": "Food",
            "amount": 50.0
        }
    ]
}
```

- **Daily Budget:** AED 150.00
- **Total Spent:** AED 50.00
- **Remaining Balance:** AED 100.00 (`Within daily budget.`)
