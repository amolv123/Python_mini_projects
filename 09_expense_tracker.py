# Expense Tracker (saves entries in expenses.csv)
import csv
from pathlib import Path
from datetime import date

FILE = Path("expenses.csv")

def add_expense():
    item = input("Expense description: ").strip()
    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Enter a valid amount.")
        return

    new_file = not FILE.exists()
    with FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["date", "description", "amount"])
        writer.writerow([date.today().isoformat(), item, amount])
    print("Expense saved.")

def view_expenses():
    if not FILE.exists():
        print("No expenses recorded.")
        return
    total = 0
    with FILE.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            amount = float(row["amount"])
            total += amount
            print(f'{row["date"]} | {row["description"]} | {amount:.2f}')
    print(f"Total expenses: {total:.2f}")

while True:
    print("\\n1. Add expense  2. View expenses  3. Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        break
    else:
        print("Invalid choice.")
