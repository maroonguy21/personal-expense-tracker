#=================
# category_totals
#=================

def category_totals(expenses):
 totals ={}

 for expense in expenses:
    if expense['category'] not in totals:
        totals[expense['category']] = expense['price']
    else:
        totals[expense['category']] += expense['price']

 return totals




#=================
# total_expenses
#=================

def total_expenses(expenses):
 total = 0

 for expense in expenses:
    total += expense['price']

 return total



#=================
# display_spending_information
#=================

def display_spending_information(expenses, totals, total):
    user_input = input('Would you like to see your spending by category? (yes/no) ').strip().lower()
    if user_input == 'yes':

       print('Available categories:')

       for i, expense in enumerate(totals.items(), start=1):
           print(f'{i}. {expense[0]}')

       category_spending = input('Enter a category to see your spending: ').strip().lower()

       if category_spending in totals:
           print(f'Total spending in {category_spending}: ${totals[category_spending]:.2f}')

           for expense in expenses:
               if expense['category'] == category_spending:
                   print(f'{expense["item"]}, ${expense["price"]:.2f}, {expense["date"]}')

       else:
           print(f'No spending found in category: {category_spending}')

    else:
       print('You chose not to see spending by category.')

    print('\nall spending information:')

    for category, category_total in totals.items():
       print(f'Total for {category}: ${category_total:.2f}')
    print(f'Total expenses: ${total:.2f}')



#=================
# monthly_summary
#=================

def monthly_summary(expenses):
    monthly_expenses = []
    monthly_categories_total = {}
    month = input('Enter the month (YYYY-MM) for the summary: ').strip()

    if len(month) != 7 or month[4] != '-' or not month[:4].isdigit() or not month[5:].isdigit() or not (1 <= int(month[5:]) <= 12):
        print('Invalid month format. Please enter in YYYY-MM format.')
        return
    
    for expense in expenses:
      if expense['date'].startswith(month):
            monthly_expenses.append(expense)

    if not monthly_expenses:
      print(f'No expenses found for {month}.')
      return
    else:
       monthly_total = 0
       for expense in monthly_expenses:
          monthly_total += expense['price']
       print(f'Total expenses for {month}: ${monthly_total:.2f}')

    for expense in monthly_expenses:
        category = expense['category']
        if category not in monthly_categories_total:
            monthly_categories_total[category] = expense['price']
        else:
            monthly_categories_total[category] += expense['price']
    print(f'\nSpending by category for {month}:')

    for category, total in monthly_categories_total.items():
        print(f'Total for {category}: ${total:.2f}')