import csv
import os

FILE_NAME = "expenses.csv"

def setup_csv():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount"])

def add_expense(date, category, amount):
    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, float(amount)])
    print(f"Added: {date} | {category} | Rs.{amount}")

def view_expenses():
    category_totals = {}
    print("\n--- ALL EXPENSES ---")
    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(f"{row['Date']} | {row['Category']:<13} | Rs.{row['Amount']}")
            cat = row["Category"]
            amt = float(row["Amount"])
            category_totals[cat] = category_totals.get(cat, 0.0) + amt

    print("\n--- TOTAL SPENT PER CATEGORY ---")
    for cat, total in category_totals.items():
        print(f"{cat:<13}: Rs.{total:.2f}")

setup_csv()

sample_expenses = [
    ("2026-12-01", "Food", 250),
    ("2026-12-02", "Transport", 120),
    ("2026-12-03", "Groceries", 850),
    ("2026-12-05", "Utilities", 1200),
    ("2026-12-06", "Food", 320),
    ("2026-12-08", "Entertainment", 500),
    ("2026-12-10", "Transport", 150),
    ("2026-12-12", "Shopping", 1800),
    ("2026-12-14", "Food", 400),
    ("2026-12-16", "Health", 650),
    ("2026-12-18", "Groceries", 920),
    ("2026-12-20", "Transport", 100),
    ("2026-12-22", "Food", 280),
    ("2026-12-25", "Entertainment", 450),
    ("2026-12-28", "Utilities", 600),
]

for date, cat, amt in sample_expenses:
    add_expense(date, cat, amt)

view_expenses()

total_spent = 0.0
category_totals = {}
unique_dates = set()

with open(FILE_NAME, mode="r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        amt = float(row["Amount"])
        cat = row["Category"]
        total_spent += amt
        unique_dates.add(row["Date"])
        category_totals[cat] = category_totals.get(cat, 0.0) + amt

highest_category = max(category_totals, key=category_totals.get)
average_per_day = total_spent / len(unique_dates)

print("\n--- MONTHLY SUMMARY ---")
print(f"Total Spent      : Rs.{total_spent:.2f}")
print(
    f"Highest Category : {highest_category} (Rs.{category_totals[highest_category]:.2f})"
)
print(
    f"Average Per Day  : Rs.{average_per_day:.2f} (across {len(unique_dates)} days)"
)
