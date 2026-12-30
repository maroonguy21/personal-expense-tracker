from database import (create_table, get_all_expenses, get_all_budgets)
from expenses import (add_expense, delete_expense, update_expenses, search_expenses)
from reports import (category_totals, total_expenses, display_spending_information, monthly_summary)
from budgets import (set_monthly_budget, view_monthly_budget, update_monthly_budget, delete_monthly_budget)
budgets = {}

#==============================================
#main programme
#==============================================

def main():
   expenses, budgets = initialise_app()

   while True:
      print('\n===== PERSONAL EXPENSE TRACKER =====')
      print('1. Add expense')
      print('2. Delete expense')
      print('3. Update expense')
      print('4. View spending information')
      print('5. Search expenses')
      print('6. Monthly summary')
      print('7. Set monthly budget')
      print('8. View monthly budget')
      print('9. Update monthly budget')
      print('10. Delete monthly budget')
      print('11. Save and exit')

      try:
         choice = int(input('Enter your choice: '))
      except ValueError:
         print('Please enter a valid number.')
         continue


      if choice == 1:
        add_expense(expenses)

      elif choice == 2:
        delete_expense(expenses)

      elif choice == 3:
        update_expenses(expenses)

      elif choice == 4:
        totals = category_totals(expenses)
        total = total_expenses(expenses)
        display_spending_information(expenses, totals, total)

      elif choice == 5:
        search_expenses(expenses)

      elif choice == 6:
        monthly_summary(expenses)
        
      elif choice == 7:
        set_monthly_budget(budgets)

      elif choice == 8:
        view_monthly_budget(expenses, budgets)

        
      elif choice == 9:
        update_monthly_budget(budgets)

      elif choice == 10:
        delete_monthly_budget(budgets)

      elif choice == 11:
        print('expenses and budgets saved. Goodbye!')
        break
      else:
         print('pick from option from 1 to 11.')

def convert_expenses_to_dict(expenses):
    expense_list = []

    for row in expenses:
        expense = {
            'id': row[0],
            'item': row[1],
            'price': row[2],
            'category': row[3],
            'date': row[4]
        }
        expense_list.append(expense)

    return expense_list 

def convert_budgets_to_dict(budgets):
    budget_list = {}

    for row in budgets:
        budget_list[row[0]] = row[1]
    return budget_list

def initialise_app():
  create_table()

  expense_rows = get_all_expenses()
  budget_rows = get_all_budgets()

  expenses = convert_expenses_to_dict(expense_rows)
  budgets = convert_budgets_to_dict(budget_rows)

  return expenses, budgets




if __name__ == '__main__':
   main()
    
            



    





    

