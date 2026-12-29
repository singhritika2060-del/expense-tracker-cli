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


def list_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\n--- Saved Expenses ---")
    for index, item in enumerate(expenses, start=1):
        print(f"{index}. {item['title']} - ₹{item['amount']:.2f}")


def show_total(expenses):
    total = sum(item["amount"] for item in expenses)
    print(f"Total expenses: ₹{total:.2f}")


def main():
    expenses = load_expenses()
    while True:
        print("\n1. Add expense")
        print("2. View all expenses")
        print("3. View total")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            title = input("Enter expense title: ")
            try:
                amount = float(input("Enter amount (₹): "))
                add_expense(expenses, title, amount)
            except ValueError:
                print("Please enter a valid number for amount.")
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()