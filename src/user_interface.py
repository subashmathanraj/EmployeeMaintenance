# This module will handle the user interface

def display_main_menu():
    print('Employee Maintenance System')
    print('1. Add Employee')
    print('2. Amend Employee')
    print('3. Delete Employee')
    print('4. Exit')

    choice = input('Enter your choice: ')
    return choice
