# Personal Diary 📝

import datetime

def add_entry():
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = input("Write your diary entry: ")
    with open("diary.txt", "a") as file:
        file.write(f"{date} - {entry}\n")
    print("✅ Entry added successfully!")

def view_entries():
    print("\n--- Your Diary Entries ---\n")
    try:
        with open("diary.txt", "r") as file:
            entries = file.readlines()
            if not entries:
                print("📭 No entries yet!")
            else:
                for e in entries:
                    print(e.strip())
    except FileNotFoundError:
        print("📭 No diary found. Add an entry first!")

while True:
    print("\n--- Personal Diary Menu ---")
    print("1. Add Entry")
    print("2. View Entries")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        add_entry()
    elif choice == "2":
        view_entries()
    elif choice == "3":
        print("👋 Exiting Personal Diary... Bye!")
        break
    else:
        print("⚠️ Invalid choice! Please try again.")
