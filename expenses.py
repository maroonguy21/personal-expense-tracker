from datetime import datetime
from database import add_expense_to_db, delete_expense_from_db, update_expense_in_db
#=================
# add expenses
#=================

def add_expense(expenses):
 choices = 'yes'
 while choices == 'yes':
    new_expense = {}
    item = input('What did you buy? ').strip()
    if item == '':
        print('Item name cannot be empty. Please enter a valid item name.')
        continue
        
    while True:
        
        try:
            price = float(input('How much did it cost? '))
        
        except ValueError:
            print('Invalid input. Please enter a valid number for the price.')
            continue

        if price <= 0:
            print('Price must be greater than zero.')
            continue

        break

    while True:
        category = input('Enter a category for your expenses: ').strip().lower()

        if category == '':
            print('Category cannot be empty. Please enter a valid category.')

            continue

        break

    today = datetime.now().strftime('%Y-%m-%d')

    expense_id = add_expense_to_db(item, price, category, today)

    new_expense = {
        'id': expense_id, 
        'item': item, 
        'price': price, 
        'category': category, 
        'date': today
    }

    expenses.append(new_expense)



    while True:
        choices = input('Do you have more expenses to add? (yes/no) ').strip().lower()
        if choices not in ['yes', 'no']:
            print('Invalid input. Please enter "yes" or "no".')
        else:
            break






#=================
# delete expenses
#=================

def delete_expense(expenses):
 while True:
    delete_choice = input('Would you like to delete an expense? (yes/no) ').strip().lower()
    if delete_choice in ['yes', 'no']:
        break
    else:
        print('Invalid input. Please enter "yes" or "no".')

 if delete_choice == 'yes':

    if not expenses:
        print('You have no expenses to delete.')

    else:
       for i, expense in enumerate(expenses, start=1):
           print(f'{i}. {expense["item"]}, ${expense["price"]:.2f}, {expense["category"]}, {expense["date"]}')
       while True:
           try:
              item_to_delete = int(input('Enter the index of the item you want to delete: ').strip())

              if 1 <= item_to_delete <= len(expenses):
                  
                  deleted_expense = expenses[item_to_delete - 1]
                  
                  delete_expense_from_db(deleted_expense['id'])  # Delete from database
                  
                  deleted_expense = expenses.pop(item_to_delete - 1)

                  print(f'Expense "{deleted_expense["item"]}" has been deleted.')
                  break
              else:
                  print(f'Invalid index. Please enter a number between 1 and {len(expenses)}.')

           except ValueError:
               print('invalid input. Please enter whole number')





#=================
# update expenses
#=================

def update_expenses(expenses):
 while True:
    update_choice = input('would you like to update an expense? (yes/no)').strip().lower()

    if update_choice == 'no':
        break
    elif update_choice == 'yes':
        if not expenses:
            print('You have no expenses to update.')   
        else:
            for i, expense in enumerate(expenses, start=1):
               print(f'{i}. {expense["item"]}, ${expense["price"]:.2f}, {expense["category"]}, {expense["date"]}')


            print('Which part would you like to update')
            print('1. Category')
            print('2. Price')
            print('3. Expense name')
            print('4. Cancel')

            try:  

                index = int(input(('enter choice: ')))

                if index == 4:
                    break

                elif index not in [1, 2, 3]:
                    print('invalid choice')

                else:
                   expense_to_update = int(input('Enter the index of the expense to update: '))
                
                
                   if 1 <= expense_to_update <= len(expenses):
                       if index == 1:
                              while True:
                                new_category = input('Enter the new category: ').strip().lower()

                                if new_category:
                                    expense = expenses[expense_to_update - 1]

                                    expense['category'] = new_category 
                                    
                                    update_expense_in_db(
                                        expense['id'],
                                        expense['item'],
                                        expense['price'],
                                        expense['category'],
                                        expense['date']
                                    ) # Update the category in the database

                                    break
                                else:
                                    print('Category cannot be empty.')


                       elif index == 2:
                            while True:
                                try:
                                    new_price = float(input('Enter the price of the new item.'))
                                    if new_price > 0:
                                        expense = expenses[expense_to_update - 1]
                                        expense['price'] = new_price

                                        update_expense_in_db(
                                            expense['id'],
                                            expense['item'],
                                            expense['price'],
                                            expense['category'],
                                            expense['date']
                                        ) # Update the price in the database

                                        break
                                    else:
                                        print('price must be greater than zero')

                                except ValueError:
                                  print('Please enter a valid number: ')


                       elif index == 3:
                           new_item = input('Enter the new expense name: ').strip()
                           if new_item:
                              
                              expense = expenses[expense_to_update - 1]

                              expense['item'] = new_item

                              update_expense_in_db(
                                  expense['id'],
                                  expense['item'],
                                  expense['price'],
                                  expense['category'],
                                  expense['date']
                              ) # Update the item name in the database


                           else:
                              print('Expense name cannot be empty')

                   else:
                       print("Invalid index. Please choose an existing expense.")
            except ValueError:
                print('invalid input. Please enter whole number or number that is in the index list')

    else:
        print('Invalid input. Please enter yes or no.')





#=================
# search expenses
#=================

def search_expenses(expenses):
   
    search = input('Enter an expense to search for: ').strip().lower()
 
    found = False

    if search == '':
        print('Search term cannot be empty. Please enter a valid expense name.')
        return
    else:
        for expense in expenses:
           if search in expense['item'].lower():
              print(f'Found: {expense["item"]}, ${expense["price"]:.2f}, {expense["category"]}, {expense["date"]}')
              found = True

        if not found:
            print(f'No expenses found for: {search}')


