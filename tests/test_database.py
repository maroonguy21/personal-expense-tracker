import database
import sqlite3
import pytest

@pytest.fixture
def test_db(tmp_path):
    db_path = tmp_path / 'test_expenses.db'

    connection = sqlite3.connect(db_path)

    cursor = connection.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item TEXT NOT NULL,
            price REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL )
            ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS budgets (
            month TEXT PRIMARY KEY,
            budget REAL NOT NULL )
            ''')

    connection.commit()
    connection.close()

    return db_path

def test_create_table(monkeypatch, test_db):

    monkeypatch.setattr(
    database,
    'connect_db',
    lambda: sqlite3.connect(test_db)
    )

    database.create_table()

    connection = sqlite3.connect(test_db)
    cursor = connection.cursor()

    cursor.execute('''
    SELECT name FROM sqlite_master WHERE type='table' AND name IN('expenses', 'budgets')
    ''')

    tables = cursor.fetchall()

    table_names = {table[0] for table in tables}

    assert table_names == {'expenses', 'budgets'}

    connection.close()

def test_add_expense_to_db(monkeypatch, test_db):
    monkeypatch.setattr(
        database,
        'connect_db',
        lambda: sqlite3.connect(test_db)
        )

    database.create_table()

    expense_id = database.add_expense_to_db('lunch', 5.50, 'Food', '2026-12-30')

    values = database.get_all_expenses()


    assert len(values) == 1
    assert expense_id == values[0][0]
    assert values[0][1] == 'lunch'
    assert values[0][2] == 5.50
    assert values[0][3] == 'Food'
    assert values[0][4] == '2026-12-30'

def test_get_all_expenses(monkeypatch, test_db):

    monkeypatch.setattr(
        database,
        'connect_db',
        lambda: sqlite3.connect(test_db)
        )

    database.create_table()

    expense_id1 = database.add_expense_to_db('lunch', 5.50, 'Food', '2026-12-30')
    expense_id2 = database.add_expense_to_db('Bus', 2.00, 'transport', '2026-12-30')

    values = database.get_all_expenses()

    assert len(values) == 2

    assert expense_id1 == values[0][0]
    assert expense_id2 == values[1][0]

    assert values[0][1] == 'lunch'
    assert values[0][2] == 5.50
    assert values[0][3] == 'Food'
    assert values[0][4] == '2026-12-30'

    assert values[1][1] == 'Bus'
    assert values[1][2] == 2.00
    assert values[1][3] == 'transport'
    assert values[1][4] == '2026-12-30'

def test_update_expense_in_db(monkeypatch, test_db):

    monkeypatch.setattr(
        database,
        'connect_db',
        lambda: sqlite3.connect(test_db)
        )

    database.create_table()

    expense_id1 = database.add_expense_to_db('lunch', 5.50, 'Food', '2026-12-30')

    database.update_expense_in_db(expense_id1, 'Dinner', 12.00, 'Food', '2026-12-30')

    values = database.get_all_expenses()

    assert len(values) == 1

    assert expense_id1 == values[0][0]

    assert values[0][1] == 'Dinner'
    assert values[0][2] == 12.00
    assert values[0][3] == 'Food'
    assert values[0][4] == '2026-12-30'

def test_delete_expense_from_db(monkeypatch, test_db):

    monkeypatch.setattr(
        database,
        'connect_db',
        lambda: sqlite3.connect(test_db)
        )

    database.create_table()

    expense_id1 = database.add_expense_to_db('lunch', 5.50, 'Food', '2026-12-30')
    expense_id2 = database.add_expense_to_db('Bus', 2.00, 'transport', '2026-12-30')

    database.delete_expense_from_db(expense_id1)

    values = database.get_all_expenses()

    assert len(values) == 1

    assert expense_id2 == values[0][0]

    assert values[0][1] == 'Bus'
    assert values[0][2] == 2.00
    assert values[0][3] == 'transport'
    assert values[0][4] == '2026-12-30'

def test_add_budget_to_db(monkeypatch, test_db):

    monkeypatch.setattr(
        database,
        'connect_db',
        lambda: sqlite3.connect(test_db)
        )

    database.create_table()

    database.add_budget_to_db('2026-12', 500.00)

    values = database.get_all_budgets()

    assert len(values) == 1

    assert values[0][0] == '2026-12'
    assert values[0][1] == 500.00

def test_get_all_budgets(monkeypatch, test_db):
    monkeypatch.setattr(
        database,
        'connect_db',
        lambda: sqlite3.connect(test_db)
    )

    database.create_table()

    database.add_budget_to_db('2026-12', 500.00)
    database.add_budget_to_db('2027-01', 700.00)

    values = database.get_all_budgets()

    assert len(values) == 2

    assert values[0][0] == '2026-12'
    assert values[0][1] == 500.00
    assert values[1][0] == '2027-01'
    assert values[1][1] == 700.00

def test_update_budget_in_db(monkeypatch, test_db):
    monkeypatch.setattr(
        database,
        'connect_db',
        lambda:sqlite3.connect(test_db)
    )

    database.create_table()

    database.add_budget_to_db('2026-12', 500.00)

    database.update_budget_in_db('2026-12', 800.00)

    values = database.get_all_budgets()

    assert len(values) == 1

    assert values[0][0] == '2026-12'
    assert values[0][1] == 800.00

def test_delete_budget_from_db(monkeypatch, test_db):

    monkeypatch.setattr(
        database,
        'connect_db',
        lambda:sqlite3.connect(test_db)
    )

    database.create_table()

    database.add_budget_to_db('2026-12', 500.00)
    database.add_budget_to_db('2027-01', 700.00)

    database.delete_budget_from_db('2026-12')

    values = database.get_all_budgets()

    assert len(values) == 1

    assert values[0][0] == '2027-01'
    assert values[0][1] == 700.00


def test_get_all_expenses_empty(monkeypatch, test_db):
    monkeypatch.setattr(
        database,
        'connect_db',
        lambda: sqlite3.connect(test_db)
    )

    database.create_table()

    expenses = database.get_all_expenses()

    assert expenses == []

def test_get_all_budgets_empty(monkeypatch, test_db):
    monkeypatch.setattr(
        database,
        'connect_db',
        lambda: sqlite3.connect(test_db)
    )

    database.create_table()

    budgets = database.get_all_budgets()

    assert budgets == []






