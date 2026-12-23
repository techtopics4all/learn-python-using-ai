"""The expense tracker's data: an Expense class and a Tracker class."""
import csv


class Expense:
    """One thing you spent money on."""

    def __init__(self, item, category, amount):
        if amount <= 0:
            raise ValueError("amount must be more than 0")
        self.item = item
        self.category = category
        self.amount = amount

    def __str__(self):
        return f"{self.item:<16}{self.category:<10}{self.amount:>8.2f}"


class Tracker:
    """A list of expenses that can be saved to a CSV file."""

    def __init__(self, path="expenses.csv"):
        self.path = path
        self.expenses = []

    def add(self, item, category, amount):
        self.expenses.append(Expense(item, category, amount))

    def total(self):
        return sum(e.amount for e in self.expenses)

    def by_category(self):
        totals = {}
        for e in self.expenses:
            totals[e.category] = totals.get(e.category, 0) + e.amount
        return totals

    def save(self):
        with open(self.path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["item", "category", "amount"])
            for e in self.expenses:
                writer.writerow([e.item, e.category, e.amount])

    def load(self):
        try:
            with open(self.path, newline="") as f:
                for row in csv.DictReader(f):
                    self.add(row["item"], row["category"], float(row["amount"]))
        except FileNotFoundError:
            pass
