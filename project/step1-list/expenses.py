# Step 1: keep expenses in a list of dictionaries
expenses = []


def add_expense(expenses, item, category, amount):
    """Add one expense to the list."""
    expense = {"item": item, "category": category, "amount": amount}
    expenses.append(expense)


def show_expenses(expenses):
    """Print every expense as a table, with the total."""
    print(f"{'Item':<12}{'Category':<10}{'Amount':>8}")
    print("-" * 30)
    total = 0
    for e in expenses:
        print(f"{e['item']:<12}{e['category']:<10}{e['amount']:>8.2f}")
        total += e["amount"]
    print("-" * 30)
    print(f"{'Total':<22}{total:>8.2f}")


add_expense(expenses, "Coffee", "Food", 3.50)
add_expense(expenses, "Bus pass", "Travel", 25.00)
add_expense(expenses, "Groceries", "Food", 42.80)
show_expenses(expenses)
