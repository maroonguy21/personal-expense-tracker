from reports import total_expenses,category_totals, monthly_summary
import expenses



def test_total_expenses():
     
    expenses = [
        {'item': 'Lunch', 'price': 5.50},
        {'item': 'Transport', 'price': 2.00}
    ]

    result = total_expenses(expenses)

    assert result == 7.50

def test_category_totals():

    expenses = [
        {'item': 'Lunch', 'price': 5.50, 'category': 'food'},
        {'item': 'Dinner', 'price': 12.00, 'category': 'food'},
        {'item': 'Bus', 'price': 2.00, 'category': 'transport'}
    ]

    result = category_totals(expenses)

    assert result == {
        'food': 17.50,
        'transport': 2.00
    }

def test_monthly_summary(monkeypatch, capsys):

    expenses = [
    {
        'item': 'Lunch',
        'price': 5.50,
        'category': 'food',
        'date': '2026-12-05'
    },
    {
        'item': 'Dinner',
        'price': 12.00,
        'category': 'food',
        'date': '2026-12-10'
    },
    {
        'item': 'Bus',
        'price': 2.00,
        'category': 'transport',
        'date': '2026-11-15'
    }
    ]

    user_inputs = iter(['2026-12'])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )

    monthly_summary(expenses)

    captured = capsys.readouterr()

    assert 'Total expenses for 2026-12: $17.50' in captured.out
    assert 'Total for food: $17.50' in captured.out






