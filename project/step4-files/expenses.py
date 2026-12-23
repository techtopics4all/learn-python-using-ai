# Step 4: save to a file and load it again
import csv

BUDGET = 100.00
FILE = "expenses.csv"
FIELDS = ["item", "category", "amount"]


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


def totals_by_category(expenses):
    """Return a dictionary: category -> total spent."""
    totals = {}
    for e in expenses:
        category = e["category"]
        totals[category] = totals.get(category, 0) + e["amount"]
    return totals


def show_summary(expenses):
    """Print the total for each category and check the budget."""
    if not expenses:
        print("No expenses yet.")
        return
    totals = totals_by_category(expenses)
    grand_total = sum(totals.values())
    for category in sorted(totals, key=totals.get, reverse=True):
        amount = totals[category]
        share = amount / grand_total * 100
        print(f"{category:<10}{amount:>8.2f}{share:>6.0f}%")
    print(f"{'Total':<10}{grand_total:>8.2f}")
    if grand_total > BUDGET:
        print(f"Over budget by {grand_total - BUDGET:.2f}!")
    else:
        print(f"Left in budget: {BUDGET - grand_total:.2f}")


def save_expenses(expenses, path=FILE):
    """Write all expenses to a CSV file."""
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def load_expenses(path=FILE):
    """Read expenses from the CSV file, or start empty."""
    try:
        with open(path, newline="") as f:
            rows = list(csv.DictReader(f))
    except FileNotFoundError:
        return []
    for row in rows:
        row["amount"] = float(row["amount"])
    return rows


def main():
    expenses = load_expenses()
    print(f"Loaded {len(expenses)} expenses.")
    while True:
        print("\n1) Add  2) Show  3) Summary  0) Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            item = input("Item: ").strip()
            category = input("Category: ").strip().title()
            amount = read_amount("Amount: ")
            add_expense(expenses, item, category, amount)
            print(f"Added {item}.")
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "0":
            save_expenses(expenses)
            print(f"Saved to {FILE}. Bye!")
            break
        else:
            print("Please choose 1, 2, 3 or 0")


main()
