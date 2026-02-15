"""
Data Handler - Manages expense data storage
"""

import csv
import os


def create_expense_file(filepath='data/expenses.csv'):
    """Creates the CSV file with headers if it doesn't exist"""
    
    # Create directory if it doesn't exist
    directory = os.path.dirname(filepath)
    if not os.path.exists(directory):
        os.makedirs(directory)
        print(f"Created directory: {directory}")
    
    # Create file with headers if it doesn't exist
    if not os.path.exists(filepath):
        with open(filepath, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['date', 'category', 'amount', 'description'])
        print(f"Created file: {filepath}")
        return True
    else:
        print(f"File already exists: {filepath}")
        return False


def add_expense(date, category, amount, description, filepath='data/expenses.csv'):
    """Add a new expense to the CSV file"""
    
    with open(filepath, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])
    print(f"Added expense: {category} - ${amount}")


# Test the functions
if __name__ == "__main__":
    print("Testing data handler...")
    create_expense_file()
    add_expense('2024-02-15', 'Food', 25.50, 'Lunch')
    print("Done!")


def get_all_expenses(filepath='data/expenses.csv'):
    """ Read all expenses from CSV file """
    expenses = []

    try:
        with open(filepath, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append(row)
            return expenses
    except FileNotFoundError:
        return []


def calculate_total(filepath='data/expenses.csv'):
    """ Calculate total spending across all expenses """
    expenses = get_all_expenses(filepath)

    total = 0

    for expense in expenses:
        total += float(expense['amount'])


        return total

