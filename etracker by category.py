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

# Filter by category
def filter_by_category(search_category):
    total = 0
    try:
        with open(FILENAME, mode="r") as file:
            reader = csv.reader(file)
            found = False
            for row in reader:
                if row[1].lower() == search_category.lower():
                    print(f"{row[0]} | {row[1]} | ₹{row[2]} | {row[3]}")
                    total += float(row[2])
                    found = True
            if found:
                print(f"💳 Total spent on {search_category}: ₹{total}")
            else:
                print(f"❌ No expenses found in category: {search_category}")
    except FileNotFoundError:
        print("⚠️ No expenses recorded yet.")

# Sample Run
# add_expense("2025-09-18", "Food", 150, "Breakfast in hostel")
# add_expense("2025-09-18", "Transport", 50, "Bus fare")
# add_expense("2025-09-18", "Food", 100, "Lunch")

view_expenses()
filter_by_category("Food")
filter_by_category("Transport")
