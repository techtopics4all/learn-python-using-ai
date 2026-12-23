"""Expense Tracker: the menu. The data lives in tracker.py."""
from tracker import Tracker

BUDGET = 100.00


def read_amount(prompt):
    """Ask again and again until the user types a number above 0."""
    while True:
        try:
            amount = float(input(prompt))
        except ValueError:
            print("Please type a number, like 12.50")
            continue
        if amount > 0:
            return amount
        print("The amount must be more than 0")


def show(tracker):
    if not tracker.expenses:
        print("No expenses yet.")
        return
    print(f"{'Item':<16}{'Category':<10}{'Amount':>8}")
    print("-" * 34)
    for e in tracker.expenses:
        print(e)
    print("-" * 34)
    print(f"{'Total':<26}{tracker.total():>8.2f}")


def summary(tracker):
    totals = tracker.by_category()
    grand_total = tracker.total()
    for category in sorted(totals, key=totals.get, reverse=True):
        share = totals[category] / grand_total * 100
        print(f"{category:<10}{totals[category]:>8.2f}{share:>6.0f}%")
    print(f"{'Total':<10}{grand_total:>8.2f}")
    if grand_total > BUDGET:
        print(f"Over budget by {grand_total - BUDGET:.2f}!")
    else:
        print(f"Left in budget: {BUDGET - grand_total:.2f}")


def main():
    tracker = Tracker()
    tracker.load()
    print(f"Loaded {len(tracker.expenses)} expenses.")
    while True:
        print("\n1) Add  2) Show  3) Summary  0) Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            item = input("Item: ").strip()
            category = input("Category: ").strip().title()
            tracker.add(item, category, read_amount("Amount: "))
            print(f"Added {item}.")
        elif choice == "2":
            show(tracker)
        elif choice == "3" and tracker.expenses:
            summary(tracker)
        elif choice == "3":
            print("No expenses yet.")
        elif choice == "0":
            tracker.save()
            print(f"Saved to {tracker.path}. Bye!")
            break
        else:
            print("Please choose 1, 2, 3 or 0")


if __name__ == "__main__":
    main()
