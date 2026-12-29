expenses = []


def add_expense(title, amount):
    if amount <= 0:
        print("Amount must be greater than 0.")
        return
    expenses.append({"title": title.strip(), "amount": amount})
    print(f"Added: {title.strip()} - ₹{amount:.2f}")


def show_total():
    total = sum(item["amount"] for item in expenses)
    print(f"Total expenses: ₹{total:.2f}")


if __name__ == "__main__":
    add_expense("Notebook", 120)
    add_expense("Tea and snacks", 45)
    show_total()