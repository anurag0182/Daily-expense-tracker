import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

# Create file if not exists
def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])

# Add new expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    if date == "":
        date = datetime.now().strftime("%Y-%m-%d")

    category = input("Enter category (Food, Travel, Rent, etc.): ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print(" Expense added successfully!\n")

# View all expenses
def view_expenses():
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)

        print("\n All Expenses:")
        for row in reader:
            print(f"Date: {row[0]}, Category: {row[1]}, Amount: ₹{row[2]}, Note: {row[3]}")
    print()

# View total expense
def total_expense():
    total = 0
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            total += float(row[2])

    print(f"\n Total Expense: ₹{total}\n")

# Filter by date
def expense_by_date():
    search_date = input("Enter date (YYYY-MM-DD): ")
    found = False

    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)

        print(f"\n Expenses on {search_date}:")
        for row in reader:
            if row[0] == search_date:
                print(f"Category: {row[1]}, Amount: ₹{row[2]}, Note: {row[3]}")
                found = True

    if not found:
        print("No expenses found on this date.")
    print()

# Main menu
def main():
    init_file()

    while True:
        print("====== Daily Expense Tracker ======")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Expense")
        print("4. View Expense by Date")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            expense_by_date()
        elif choice == "5":
            print(" Exiting... Thank you!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
