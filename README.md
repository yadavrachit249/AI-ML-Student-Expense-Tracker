# Student Expense Tracker 💰

A simple command-line Python program to help college students track their daily expenses and stay within their monthly budget.

---

## What is this project?

As a college student, I realized I always run out of money before the end of the month and I never know where my money goes. So I made this expense tracker to help me (and other students) keep track of spending.

This project was made for the BYOP (Bring Your Own Project) assignment in my Python Programming course.

---

## Features

- Set a monthly budget
- Add expenses under different categories (Food, Transport, Stationary, etc.)
- View all your expenses in a table format
- See a summary of spending by category with percentages
- Delete a wrong entry
- All data is saved to a file so it doesn't get lost when you close the program

---

## Requirements

- Python 3.x (I used Python 3.11)
- No extra libraries needed! Only uses built-in modules (`json`, `os`, `datetime`)

---

## How to Run

1. Download or clone this repository
2. Open terminal / command prompt in the project folder
3. Run this command:

```
python expense_tracker.py
```

That's it! The program will start and show you a menu.

---

## How to Use

When you run the program, you will see a menu like this:

```
========================================
     STUDENT EXPENSE TRACKER
========================================
1. Set Monthly Budget
2. Add Expense
3. View All Expenses
4. View Category Summary
5. Delete an Expense
6. Exit
========================================
```

**Step 1:** First set your monthly budget using option 1.

**Step 2:** Add expenses whenever you spend money using option 2. You can choose from these categories:
- Food
- Transport
- Stationary
- Entertainment
- Clothes
- Other

**Step 3:** Use option 3 to see all your expenses and how much budget is remaining.

**Step 4:** Use option 4 to see which category you're spending the most in.

---

## Example Output

```
--- All Expenses ---
#     Date         Category        Amount     Description
------------------------------------------------------------
1     28-03-2026   Food            Rs52.00    Lunch at canteen
2     29-03-2026   Transport       Rs30.00    Bus fare
3     30-03-2026   Stationary      Rs120.00   New notebook
------------------------------------------------------------
Total Spent: Rs 202.00
Monthly Budget: Rs 3000.00
Remaining: Rs 2798.00
```

---

## File Structure

```
project/
│
├── expense_tracker.py   # Main Python program
├── expenses.json        # Data file (created automatically when you add expenses)
└── README.md            # This file
```

---

## How data is stored

The expenses are saved in a file called `expenses.json`. This is a simple text file in JSON format. It gets created automatically the first time you add an expense. You don't need to create it manually.

Example of what the file looks like:

```json
{
    "budget": 3000.0,
    "expenses": [
        {
            "category": "Food",
            "amount": 52.0,
            "description": "Lunch at canteen",
            "date": "28-03-2026"
        }
    ]
}
```

---

## Challenges I faced

- I didn't know how to save data between runs at first. I learned about the `json` module and file handling to solve this.
- Formatting the table output neatly took some trial and error with f-strings.

---

## Future improvements (if I had more time)

- Add a graphical interface using Tkinter
- Monthly reports (right now all expenses are together)
- Export to Excel or PDF

---

## Author

Rachit Yadav
First Year B.Tech CSE Student  
BYOP Project — Python Programming Course
