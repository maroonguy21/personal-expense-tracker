from database import add_budget_to_db, update_budget_in_db, delete_budget_from_db

#=================
# set monthly budget
#=================

def set_monthly_budget(budgets):

    while True:
        try:
            month = input('Enter the month (YYYY-MM) that you want to set a budget for: ').strip()
            if len(month) != 7 or month[4] != '-' or not month[:4].isdigit() or not month[5:].isdigit() or not (1 <= int(month[5:]) <= 12):
               print('Invalid month format. Please enter in YYYY-MM format.')
               continue

            budget = float(input(f'Enter the monthly budget for {month}: $'))

            if budget <= 0:
               print('Budget must be greater than zero.')
               continue
            else:
               break

        except ValueError:
          print('Invalid input. Please enter a valid number for the budget.')
          continue
    
    budgets[month] = budget

    add_budget_to_db(month, budget)

    print(f'Monthly budget for {month} set to ${budget:.2f}')





#=================
# view monthly budget
#=================

def view_monthly_budget(expenses, budgets):
    month = input('Enter the month (YYYY-MM) to view the remaining budget: ').strip()

    if month in budgets:
        monthly_spending = 0
        for expense in expenses:
           if expense['date'].startswith(month):
               monthly_spending += expense['price']

        remaining_budget = budgets[month] - monthly_spending
        print(f'Monthly budget for {month}: ${budgets[month]:.2f}')
        print(f'Total spending for {month}: ${monthly_spending:.2f}')
        print(f'Remaining budget for {month}: ${remaining_budget:.2f}')

        if remaining_budget < 0:
            print(f'Warning: You have exceeded your budget for {month} by ${-remaining_budget:.2f}.')
        elif remaining_budget == 0:
            print(f'You have reached your budget limit for {month}.')
        else:
            print(f'You are within your budget for {month}.')

        budget_percentage = (monthly_spending / budgets[month]) * 100
        print(f'You have spent {budget_percentage:.2f}% of your budget for {month}.')

        

    else:
        print(f'No budget set for {month}.')


def update_monthly_budget(budgets):

    if not budgets:
        print('No budgets found. Please set a budget first.')
        return

    print('\n=====EXISTING BUDGETS=====')

    for month, budget in budgets.items():
        print(f'{month}: ${budget:.2f}')

    while True:
        month = input('Enter the month (YYYY-MM) to update the budget for: ').strip()

        if month not in budgets:
            print(f'No budget found for {month}. Please enter a valid month.')
            continue

        break

    while True:
        try:
            new_budget = float(input(f'Enter the new budget for {month}: $'))

            if new_budget <= 0:
                print('Budget must be greater than zero.')
                continue
            else:
                break

        except ValueError:
            print('Invalid input. Please enter a valid number for the budget.')
            continue

    budgets[month] = new_budget

    update_budget_in_db(month, new_budget)

    print(f'Monthly budget for {month} updated to ${new_budget:.2f}')

def delete_monthly_budget(budgets):

    if not budgets:
        print('No budgets found. Please set a budget first.')
        return

    print('\n=====EXISTING BUDGETS=====')


    for month, budget in budgets.items():
        print(f'{month}: ${budget:.2f}')

    while True:
        month = input('Enter the month (YYYY-MM) to delete the budget for: ').strip()

        if month not in budgets:
            print(f'No budget found for {month}. Please enter a valid month.')
            continue

        break

    delete_budget_from_db(month)
    del budgets[month]
    print(f'Monthly budget for {month} deleted.')