import csv

FILENAME = "expenses.csv"

# Add an expense
def add_expense(date, category, amount, description):
    with open(FILENAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])
    print("✅ Expense saved to file!")

# View all expenses
def view_expenses():
    try:
        with open(FILENAME, mode="r") as file:
            reader = csv.reader(file)
            for i, row in enumerate(reader, start=1):
                print(f"{i}. {row[0]} | {row[1]} | ₹{row[2]} | {row[3]}")
    except FileNotFoundError:
        print("⚠️ No expenses recorded yet.")

# Total expenses
def total_expenses():
    total = 0
    try:
        with open(FILENAME, mode="r") as file:
            reader = csv.reader(file)
            for row in reader:
                total += float(row[2])
        print(f"💰 Total Expenses: ₹{total}")
    except FileNotFoundError:
        print("⚠️ No expenses recorded yet.")

# Sample Run
add_expense("2025-09-18", "Food", 150, "Breakfast in hostel")
add_expense("2025-09-18", "Transport", 50, "Bus fare")
view_expenses()
total_expenses()
