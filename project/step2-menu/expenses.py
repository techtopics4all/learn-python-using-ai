# Step 2: a menu that reads input safely


def add_expense(expenses, item, category, amount):
    """Add one expense to the list."""
    expense = {"item": item, "category": category, "amount": amount}
    expenses.append(expense)


def show_expenses(expenses):
    """Print every expense as a table, with the total."""
    if not expenses:
        print("No expenses yet.")
        return
    print(f"{'Item':<12}{'Category':<10}{'Amount':>8}")
    print("-" * 30)
    total = 0
    for e in expenses:
        print(f"{e['item']:<12}{e['category']:<10}{e['amount']:>8.2f}")
        total += e["amount"]
    print("-" * 30)
    print(f"{'Total':<22}{total:>8.2f}")


def read_amount(prompt):
    """Ask again and again until the user types a number above 0."""
    while True:
        text = input(prompt)
        try:
            amount = float(text)
        except ValueError:
            print("Please type a number, like 12.50")
            continue
        if amount <= 0:
            print("The amount must be more than 0")
            continue
        return amount


def main():
    expenses = []
    while True:
        print("\n1) Add  2) Show  0) Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            item = input("Item: ").strip()
            category = input("Category: ").strip().title()
            amount = read_amount("Amount: ")
            add_expense(expenses, item, category, amount)
            print(f"Added {item}.")
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Please choose 1, 2 or 0")


main()
