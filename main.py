"""
Expense Tracker - Main Program
Run this file to use the expense tracker
"""

import data_handler
from datetime import datetime


def display_menu():
    """Show the main menu"""
    print("\n" + "="*50)
    print("  EXPENSE TRACKER")
    print("="*50)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. Exit")
    print("-"*50)


def add_expense_interactive():
    """Get expense details from user and add to file"""
    print("\n--- ADD NEW EXPENSE ---")
    
    # Get category
    print("\nCategories: Food, Transport, Bills, Entertainment, Other")
    category = input("Category: ")
    
    # Get amount
    amount = input("Amount: $")
    
    # Get description
    description = input("Description: ")
    
    # Use today's date
    date = datetime.now().strftime('%Y-%m-%d')
    
    # Add to file
    data_handler.add_expense(date, category, amount, description)
    print("\n✓ Expense added successfully!")


def view_expenses():
    """Display all expenses from the CSV file"""
    print("\n--- ALL EXPENSES ---")
    
    try:
        with open('data/expenses.csv', 'r') as file:
            lines = file.readlines()
            
            if len(lines) <= 1:
                print("No expenses yet!")
            else:
                # Print header
                print(lines[0].strip())
                print("-"*50)
                # Print all expenses
                for line in lines[1:]:
                    print(line.strip())
    except FileNotFoundError:
        print("No expense file found. Add an expense first!")


def view_total():
    """ Display Total Spending """
    total = data_handler.calculate_total()
    print(f"\n💰 TOTAL SPENDING: ${total:.2f}")


def main():
    """Main program loop"""
    # Create file if it doesn't exist
    data_handler.create_expense_file()
    
    # Main loop
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-3): ")
        
        if choice == '1':
            add_expense_interactive()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            view_total()
        elif choice == '4':
            print("\nGoodbye! Thanks for using Expense Tracker!")
            break
        else:
            print("\n✗ Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()
