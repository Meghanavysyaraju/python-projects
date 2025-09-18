expenses = []

def add_expense(date, category, amount, description):
    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    }
    expenses.append(expense)
    print("✅ Expense added successfully!")

def view_expenses():
    if not expenses:
        print("No expenses yet.")
    else:
        for i, expense in enumerate(expenses, start=1):
            print(f"{i}. {expense['date']} | {expense['category']} | ₹{expense['amount']} | {expense['description']}")

def total_expenses():
    total = sum(exp['amount'] for exp in expenses)
    print(f"💰 Total Expenses: ₹{total}")

# Sample Run
add_expense("2025-09-18", "Food", 150, "Breakfast in hostel")
add_expense("2025-09-18", "Transport", 50, "Bus fare")
view_expenses()
total_expenses()
