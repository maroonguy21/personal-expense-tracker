import budgets
from budgets import set_monthly_budget,update_monthly_budget,delete_monthly_budget, view_monthly_budget

def test_set_monthly_budget(monkeypatch):

    budgets_dict = {}

    db_calls = []

    user_inputs = iter([
        '2026-12',
        '500'
    ])

    monkeypatch.setattr(
        budgets,
        'add_budget_to_db',
        lambda month, budget: db_calls.append((month,budget))
    )



    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )

    set_monthly_budget(budgets_dict)

    assert db_calls == [('2026-12', 500.0)]

    assert budgets_dict == {'2026-12': 500.0}

def test_update_monthly_budget(monkeypatch):

    budgets_dict = {
    '2026-12': 500.0
    }

    db_calls = []

    user_inputs = iter([
        '2026-12',
        '800'
    ])

    monkeypatch.setattr(
        budgets,
        'update_budget_in_db',
        lambda month, budget: db_calls.append((month,budget))
    )

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )

    update_monthly_budget(budgets_dict)

    assert db_calls == [('2026-12', 800.0)]

    assert budgets_dict == {'2026-12': 800.0}

def test_delete_monthly_budget(monkeypatch):

    budgets_dict = {
        '2026-12': 500.0,
        '2027-01': 800.0
    }

    db_calls = []

    user_inputs = iter([
        '2026-12'
    ])

    monkeypatch.setattr(
        budgets,
        'delete_budget_from_db',
        lambda month: db_calls.append((month))
    )

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )

    delete_monthly_budget(budgets_dict)

    assert db_calls == ['2026-12']

    assert budgets_dict == {'2027-01': 800}

def test_view_monthly_budget(monkeypatch, capsys):

    budgets_dict = {
    '2026-12': 500.0
    }

    expenses = [
    {
        'item': 'Lunch',
        'price': 50.0,
        'category': 'food',
        'date': '2026-12-05'
    },
    {
        'item': 'Transport',
        'price': 20.0,
        'category': 'transport',
        'date': '2026-12-10'
    }
    ]

    user_inputs = iter([
        '2026-12'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )

    view_monthly_budget(expenses, budgets_dict)

    captured = capsys.readouterr()

    assert 'Monthly budget for 2026-12: $500.00' in captured.out
    assert 'Total spending for 2026-12: $70.00' in captured.out
    assert 'Remaining budget for 2026-12: $430.00' in captured.out
    assert '14.00%' in captured.out

def test_set_monthly_budget_invalid_amount(monkeypatch, capsys):
    budgets_dict = {}

    user_inputs = iter([
        '2026-12',
        '0',
        '2026-12'
        '-100',
        '2026-12',
        '500'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )

    monkeypatch.setattr(
        budgets,
        'add_budget_to_db',
        lambda month, budget: None
    )

    set_monthly_budget(budgets_dict)

    captured = capsys.readouterr()

    assert 'Budget must be greater than zero.'in captured.out
    assert len(budgets_dict) == 1
    assert budgets_dict['2026-12'] == 500.00

def test_set_monthly_budget_invalid_month(monkeypatch, capsys):
    budgets_dict = {}

    user_inputs = iter([
        '2026/12',
        '2026-13',
        '2026-1',
        '2026-12',
        '500'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )

    monkeypatch.setattr(
        budgets,
        'add_budget_to_db',
        lambda month, budget: None
    )

    set_monthly_budget(budgets_dict)

    captured = capsys.readouterr()

    assert 'Invalid month format. Please enter in YYYY-MM format.' in captured.out
    assert len(budgets_dict) == 1
    assert budgets_dict['2026-12'] == 500.00







