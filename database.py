import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def connect_db():
    db_path = os.path.join(BASE_DIR, 'expenses.db')

    print(f"Connecting to database at: {db_path}")  # Debugging line

    connection = sqlite3.connect(db_path)
    return connection

def create_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item TEXT NOT NULL,
            price REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS budgets (
            month TEXT PRIMARY KEY,
            budget REAL NOT NULL
        )
    ''')

    connection.commit()
    connection.close()

def add_expense_to_db(item, price, category, date):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute('''
        INSERT INTO expenses (item, price, category, date)
        VALUES (?, ?, ?, ?)
    ''', (item, price, category, date))

    expense_id = cursor.lastrowid

    connection.commit()
    connection.close()

    print(f"Added expense to database: {item}, ${price:.2f}, {category}, {date} with ID {expense_id}")  # Debugging line

    return expense_id

def get_all_expenses():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM expenses')
    expenses = cursor.fetchall()
    connection.close()
    return expenses

def update_expense_in_db(expense_id, item, price, category, date):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute('''
        UPDATE expenses
        SET item = ?, price = ?, category = ?, date = ?
        WHERE id = ?
    ''', (item, price, category, date, expense_id))
    print(cursor.rowcount, "record(s) updated.")

    connection.commit()
    connection.close()

def delete_expense_from_db(expense_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
    print(cursor.rowcount, "record(s) deleted.")
    connection.commit()
    connection.close()


def add_budget_to_db(month, budget):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute('''
        INSERT OR REPLACE INTO budgets (month, budget)
        VALUES (?, ?)
    ''', (month, budget))

    connection.commit()
    connection.close()

def get_all_budgets():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM budgets')

    budgets = cursor.fetchall()
    connection.close()
    return budgets

def update_budget_in_db(month, budget):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute('''
        UPDATE budgets
        SET budget = ?
        WHERE month = ?
    ''', (budget, month))

    print(cursor.rowcount, "record(s) updated.")

    connection.commit()
    connection.close()

def delete_budget_from_db(month):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute('DELETE FROM budgets WHERE month = ?', (month,))
    print(cursor.rowcount, "record(s) deleted.")

    connection.commit()
    connection.close()


if __name__ == '__main__':
    create_table()
    print("Database and table created successfully.")