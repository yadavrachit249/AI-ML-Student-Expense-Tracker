# Student Expense Tracker
# Made by a first year CS student
# This program helps college students track their monthly expenses and budget

import json
import os
from datetime import datetime

# File to save data
DATA_FILE = "expenses.json"

def load_data():
    """Load expenses from file"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    # Return default structure if no file exists
    return {
        "budget": 0,
        "expenses": []
    }

def save_data(data):
    """Save expenses to file"""
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)
    print("Data saved successfully!")

def set_budget(data):
    """Let user set their monthly budget"""
    print("\n--- Set Monthly Budget ---")
    try:
        budget = float(input("Enter your monthly budget (in Rs): "))
        if budget <= 0:
            print("Budget must be a positive number!")
            return
        data["budget"] = budget
        save_data(data)
        print(f"Budget set to Rs {budget:.2f}")
    except ValueError:
        print("Invalid input! Please enter a number.")

def add_expense(data):
    """Add a new expense"""
    print("\n--- Add Expense ---")
    
    # Categories a college student might use
    categories = ["Food", "Transport", "Stationary", "Entertainment", "Clothes", "Other"]
    
    print("Categories:")
    for i, cat in enumerate(categories, 1):
        print(f"  {i}. {cat}")
    
    try:
        choice = int(input("Choose category (1-6): "))
        if choice < 1 or choice > 6:
            print("Invalid choice!")
            return
        category = categories[choice - 1]
        
        amount = float(input("Enter amount (in Rs): "))
        if amount <= 0:
            print("Amount must be positive!")
            return
        
        description = input("Enter description (optional): ")
        if description == "":
            description = category  # default description
        
        # Create expense entry
        expense = {
            "category": category,
            "amount": amount,
            "description": description,
            "date": datetime.now().strftime("%d-%m-%Y")
        }
        
        data["expenses"].append(expense)
        save_data(data)
        print(f"Expense of Rs {amount:.2f} added under {category}!")
        
    except ValueError:
        print("Invalid input! Please enter valid numbers.")

def view_expenses(data):
    """Show all expenses"""
    print("\n--- All Expenses ---")
    
    if len(data["expenses"]) == 0:
        print("No expenses recorded yet.")
        return
    
    total = 0
    print(f"{'#':<5} {'Date':<12} {'Category':<15} {'Amount':<10} {'Description'}")
    print("-" * 60)
    
    for i, expense in enumerate(data["expenses"], 1):
        print(f"{i:<5} {expense['date']:<12} {expense['category']:<15} Rs{expense['amount']:<9.2f} {expense['description']}")
        total += expense["amount"]
    
    print("-" * 60)
    print(f"Total Spent: Rs {total:.2f}")
    
    if data["budget"] > 0:
        remaining = data["budget"] - total
        print(f"Monthly Budget: Rs {data['budget']:.2f}")
        if remaining >= 0:
            print(f"Remaining: Rs {remaining:.2f}")
        else:
            print(f"OVER BUDGET by Rs {abs(remaining):.2f} !!!")

def view_summary(data):
    """Show category-wise spending summary"""
    print("\n--- Spending Summary by Category ---")
    
    if len(data["expenses"]) == 0:
        print("No expenses to summarize.")
        return
    
    # Group by category
    category_totals = {}
    for expense in data["expenses"]:
        cat = expense["category"]
        if cat in category_totals:
            category_totals[cat] += expense["amount"]
        else:
            category_totals[cat] = expense["amount"]
    
    total = sum(category_totals.values())
    
    print(f"{'Category':<15} {'Amount':<12} {'Percentage'}")
    print("-" * 40)
    
    for category, amount in category_totals.items():
        percentage = (amount / total) * 100
        print(f"{category:<15} Rs{amount:<11.2f} {percentage:.1f}%")
    
    print("-" * 40)
    print(f"Total: Rs {total:.2f}")

def delete_expense(data):
    """Delete an expense"""
    print("\n--- Delete Expense ---")
    
    if len(data["expenses"]) == 0:
        print("No expenses to delete!")
        return
    
    view_expenses(data)
    
    try:
        choice = int(input("\nEnter expense number to delete (0 to cancel): "))
        if choice == 0:
            return
        if choice < 1 or choice > len(data["expenses"]):
            print("Invalid choice!")
            return
        
        removed = data["expenses"].pop(choice - 1)
        save_data(data)
        print(f"Deleted: {removed['description']} - Rs {removed['amount']:.2f}")
        
    except ValueError:
        print("Please enter a valid number!")

def show_menu():
    """Display main menu"""
    print("\n========================================")
    print("     STUDENT EXPENSE TRACKER")
    print("========================================")
    print("1. Set Monthly Budget")
    print("2. Add Expense")
    print("3. View All Expenses")
    print("4. View Category Summary")
    print("5. Delete an Expense")
    print("6. Exit")
    print("========================================")

def main():
    """Main function - runs the program"""
    print("Welcome to Student Expense Tracker!")
    print("This tool helps you manage your college expenses.")
    
    data = load_data()
    
    while True:
        show_menu()
        
        try:
            choice = int(input("Enter your choice (1-6): "))
        except ValueError:
            print("Please enter a number between 1 and 6!")
            continue
        
        if choice == 1:
            set_budget(data)
        elif choice == 2:
            add_expense(data)
        elif choice == 3:
            view_expenses(data)
        elif choice == 4:
            view_summary(data)
        elif choice == 5:
            delete_expense(data)
        elif choice == 6:
            print("\nThank you for using Student Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")

# Run the program
if __name__ == "__main__":
    main()
