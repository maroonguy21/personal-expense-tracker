# Personal Expense Tracker

A Python-based personal expense tracking application that allows users to manage daily expenses, monitor monthly spending habits, and set budgets. Expense and budget records are stored persistently using SQLite.


## Features

- Add, update, delete, and view expenses
- Search for expenses
- Categorise expenses
- Calculate total spending and category-wise spending
- Generate monthly spending summaries
- Set, update, and delete monthly budgets
- Track spending against monthly budgets
- Store expense and budget records using SQLite
- Automated testing using pytest



## Technology Stack

- **Language:** Python
- **Database:** SQLite
- **Testing:** pytest
- **Version Control:** Git
- **Repository Hosting:** GitHub



## Project Structure

```
personal-expense-tracker/
│
├── main.py              # Main application and menu
├── expenses.py          # Expense management functions
├── budgets.py           # Monthly budget management
├── reports.py           # Spending reports and summaries
├── database.py          # SQLite database operations
├── tests/               # Automated test files
│   ├── test_expenses.py
│   ├── test_budgets.py
│   ├── test_reports.py
│   └── test_database.py
│
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```
git clone https://github.com/maroonguy21/personal-expense-tracker.git
```

### 2. Navigate into the project folder

```
cd personal-expense-tracker
```

### 3. Run the application

```
python main.py
```

### 4. Run the automated tests

Install pytest:

```
pip install pytest
```

Run the tests:

```
python -m pytest -v
```

## Testing

This project uses pytest for automated testing.

The test suite covers:

- Expense creation, deletion, and updating
- Input validation and error handling
- SQLite database operations
- Monthly budget management
- Spending calculations and reports

Test results: 31 tests passed.

## Future Improvements

- Develop a graphical user interface using Streamlit
- Add data visualisation for spending patterns
- Implement expense filtering by date and category
- Add data export functionality (CSV)
- Deploy the application online

