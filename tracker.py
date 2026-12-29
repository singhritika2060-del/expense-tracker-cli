expenses = []


def add_expense(title, amount):
    clean_title = title.strip()
    if not clean_title:
        print("Expense title cannot be empty.")
        return
    if amount <= 0:
        print("Amount must be greater than 0.")
        return
    expenses.append({"title": clean_title, "amount": amount})
    print(f"Added: {clean_title} - ₹{amount:.2f}")


def show_total():
    total = sum(item["amount"] for item in expenses)
    print(f"Total expenses: ₹{total:.2f}")


if __name__ == "__main__":
    title = input("Enter expense title: ")
    try:
        amount = float(input("Enter amount (₹): "))
        add_expense(title, amount)
        show_total()
    except ValueError:
        print("Please enter a valid number for amount.")