tasks = []

def show_tasks():
    if not tasks:
        print("📂 No tasks found.")
    else:
        print("\n📝 Your Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def todo_list():
    print("✅ Welcome to To-Do List App")
    while True:
        print("\nOptions:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Enter choice (1-4): ")

        if choice == '1':
            task = input("Enter task: ")
            tasks.append(task)
            print("✔ Task added!")
        elif choice == '2':
            show_tasks()
        elif choice == '3':
            show_tasks()
            if tasks:
                try:
                    task_num = int(input("Enter task number to remove: "))
                    if 1 <= task_num <= len(tasks):
                        removed = tasks.pop(task_num - 1)
                        print(f"🗑 Removed: {removed}")
                    else:
                        print("❌ Invalid number")
                except ValueError:
                    print("⚠ Please enter a valid number")
        elif choice == '4':
            print("👋 Exiting To-Do List App...")
            break
        else:
            print("❌ Invalid choice, try again!")

todo_list()
