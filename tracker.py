import json
from pathlib import Path

DATA_FILE = Path("expenses.json")


def load_expenses():
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_expenses(expenses):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2)


def add_expense(expenses, title, amount):
    clean_title = title.strip()
    if not clean_title:
        print("Expense title cannot be empty.")
        return
    if amount <= 0:
        print("Amount must be greater than 0.")
        return
    expenses.append({"title": clean_title, "amount": amount})
    save_expenses(expenses)
    print(f"Added and saved: {clean_title} - ₹{amount:.2f}")


def show_total(expenses):
    total = sum(item["amount"] for item in expenses)
    print(f"Total expenses: ₹{total:.2f}")


if __name__ == "__main__":
    expenses = load_expenses()
    title = input("Enter expense title: ")
    try:
        amount = float(input("Enter amount (₹): "))
        add_expense(expenses, title, amount)
        show_total(expenses)
    except ValueError:
        print("Please enter a valid number for amount.")