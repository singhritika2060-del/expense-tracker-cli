import json
import os

FILE_NAME = "expenses.json"


def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)


def add_expense(expenses):
    title = input("Expense name: ").strip()
    category = input("Category (e.g., Food, Travel, Bills): ").strip().title() or "General"
    while True:
        try:
            amount = float(input("Amount: "))
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a number.")

    expenses.append({"title": title, "category": category, "amount": amount})
    save_expenses(expenses)
    print(f"Added '{title}' ({category}) - ₹{amount:.2f}")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\n--- All Expenses ---")
    for i, exp in enumerate(expenses, start=1):
        cat = exp.get("category", "General")
        print(f"{i}. {exp['title']} | {cat} | ₹{exp['amount']:.2f}")


def view_total_and_categories(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    total = sum(exp["amount"] for exp in expenses)
    print(f"\nTotal spending: ₹{total:.2f}")

    totals_by_cat = {}
    for exp in expenses:
        cat = exp.get("category", "General")
        totals_by_cat[cat] = totals_by_cat.get(cat, 0) + exp["amount"]

    print("--- By Category ---")
    for cat, cat_total in totals_by_cat.items():
        print(f"{cat}: ₹{cat_total:.2f}")


def delete_expense(expenses):
    if not expenses:
        print("No expenses to delete.")
        return
    view_expenses(expenses)
    try:
        choice = int(input("Enter the number of the expense to delete: "))
        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)
            save_expenses(expenses)
            print(f"Deleted '{removed['title']}' (₹{removed['amount']:.2f}).")
        else:
            print("Invalid number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    expenses = load_expenses()
    while True:
        print("\n1. Add expense")
        print("2. View all expenses")
        print("3. View total & category summary")
        print("4. Delete an expense")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_total_and_categories(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    main()