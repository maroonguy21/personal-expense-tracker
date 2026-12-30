import expenses

def test_add_expense(monkeypatch):

    expenses_list = []

    user_inputs = iter([
        'Lunch',
        '5.50',
        'food',
        'no'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt = '': next(user_inputs)
    )

    monkeypatch.setattr(
        expenses,
        'add_expense_to_db',
        lambda item, price, category, date: 101
    )

    expenses.add_expense(expenses_list)

    assert len(expenses_list) == 1
    assert expenses_list[0]['id'] == 101
    assert expenses_list[0]['item'] == 'Lunch'
    assert expenses_list[0]['price'] == 5.50
    assert expenses_list[0]['category'] == 'food'    


def test_delete_expenses(monkeypatch):

    expenses_list = [
        {
            'id': 101,
            'item': 'Lunch',
            'price': 5.50,
            'category': 'food',
            'date': '2026-12-29'
        }
    ]

    user_inputs = iter(['yes', '1'])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )

    deleted_ids = []

    monkeypatch.setattr(
        expenses,
        'delete_expense_from_db',
        lambda expense_id: deleted_ids.append(expense_id)
    )

    expenses.delete_expense(expenses_list)

    assert len(expenses_list) == 0

    assert deleted_ids == [101]

def test_update_expense_category(monkeypatch):

    expenses_list = [
        {
            'id': 101,
            'item': 'Lunch',
            'price': 5.50,
            'category': 'food',
            'date': '2026-12-29'
        }
    ]

    user_inputs = iter([
        'yes',  # Confirm update
        '1',    # Choose category
        '1',    # Select first expense
        'transport',  # New category
        'no'  # New category
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )

    updated_expenses = []

    monkeypatch.setattr(
        expenses,
        'update_expense_in_db',
        lambda expense_id, item, price, category, date:
            updated_expenses.append(category)
    )

    expenses.update_expenses(expenses_list)

    assert expenses_list[0]['category'] == 'transport'
    assert updated_expenses == ['transport']

def test_update_expense_price(monkeypatch):

    expenses_list = [
        {
            'id': 101,
            'item': 'Lunch',
            'price': 5.50,
            'category': 'food',
            'date': '2026-12-29'
        }
    ]

    user_inputs = iter([
        'yes',
        '2',
        '1',
        '9.99',
        'no'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )

    updated_price = []

    monkeypatch.setattr(
            expenses,
            'update_expense_in_db',
            lambda expense_id, item, price, category, date:
                updated_price.append(price)
        )

    expenses.update_expenses(expenses_list)

    assert expenses_list[0]['price'] == 9.99
    assert updated_price == [9.99]

def test_update_expense_name(monkeypatch):

    expenses_list = [
            {
                'id': 101,
                'item': 'Lunch',
                'price': 5.50,
                'category': 'food',
                'date': '2026-12-29'
            }
        ]

    user_inputs = iter([
            'yes',
            '3',       # Choose expense name
            '1',       # Select first expense
            'Dinner',  # New name
            'no'
        ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )   

    updated_name = []


    monkeypatch.setattr(
            expenses,
            'update_expense_in_db',
            lambda expense_id, item, price, category, date:
                updated_name.append(item)
        )

    expenses.update_expenses(expenses_list)

    assert expenses_list[0]['item'] == 'Dinner'
    assert updated_name == ['Dinner']

def test_add_expense_empty_item(monkeypatch, capsys):

    expenses_list = []

    user_inputs = iter([
        '',
        'Lunch',
        '5.50',
        'food',
        'no'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )   

    monkeypatch.setattr(
        expenses,
        'add_expense_to_db',
        lambda item, price, category, date: 101
    )

    expenses.add_expense(expenses_list)

    captured = capsys.readouterr()

    assert 'Item name cannot be empty. Please enter a valid item name.' in captured.out
    assert len(expenses_list) == 1
    assert expenses_list[0]['item'] == 'Lunch'

def test_add_expense_invalid_price(monkeypatch, capsys):

    expenses_list = []

    user_inputs = iter([
        'Lunch',
        '-5',
        '0',
        '5.50',
        'food',
        'no'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )   

    monkeypatch.setattr(
        expenses,
        'add_expense_to_db',
        lambda item, price, category, date: 101
    )

    expenses.add_expense(expenses_list)

    captured = capsys.readouterr()

    assert 'Price must be greater than zero.' in captured.out
    assert len(expenses_list) == 1
    assert expenses_list[0]['price'] == 5.50

def test_add_expense_non_numeric_price(monkeypatch, capsys):
    expenses_list = []

    user_inputs = iter([
        'Lunch',
        'abc',
        '5.50',
        'food',
        'no'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )

    monkeypatch.setattr(
        expenses,
        'add_expense_to_db',
        lambda item, price, category, date: 101
    )

    expenses.add_expense(expenses_list)

    captured = capsys.readouterr()

    assert 'Invalid input. Please enter a valid number for the price.' in captured.out
    assert len(expenses_list) == 1
    assert expenses_list[0]['price'] == 5.50

def test_add_expense_empty_category(monkeypatch, capsys):

    expenses_list = []


    user_inputs = iter([
        'Lunch',
        '5.50',
        '',
        'food',
        'no'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt='': next(user_inputs)
    )

    monkeypatch.setattr(
        expenses,
        'add_expense_to_db',
        lambda item, price, category, date: 101
    )

    expenses.add_expense(expenses_list)

    captured = capsys.readouterr()

    assert 'Category cannot be empty. Please enter a valid category.' in captured.out
    assert len(expenses_list) == 1
    assert expenses_list[0]['category'] == 'food'

def test_delete_nonexistent_expense(monkeypatch, capsys):
    expenses_list = [
        {
            'id': 1,
            'item': 'Lunch',
            'price': 5.50,
            'category': 'food',
            'date': '2026-12-30'
        }
    ]

    user_inputs = iter([
        'yes',
        '999',
        '1'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt ='': next(user_inputs)
    )

    expenses.delete_expense(expenses_list)

    captured = capsys.readouterr()

    assert "Invalid index." in captured.out
    assert len(expenses_list) == 0

def test_update_nonexistent_expense(monkeypatch, capsys):

    expenses_list = [
        {
            'id': 1,
            'item': 'Lunch',
            'price': 5.50,
            'category': 'food',
            'date': '2026-12-30'
        }
    ]

    user_inputs = iter([
       'yes',  # Choose to update
       '1',    # Choose category
       '999',  # Invalid expense index
       'no'     # Cancel
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda prompt ='': next(user_inputs)
    )

    expenses.update_expenses(expenses_list)

    captured = capsys.readouterr()

    assert 'Invalid index.' in captured.out
    assert expenses_list[0]['id'] == 1
    assert expenses_list[0]['item'] == 'Lunch'
    assert expenses_list[0]['price'] == 5.50
    assert expenses_list[0]['category'] == 'food'
    assert expenses_list[0]['date'] == '2026-12-30'




    

    














    


