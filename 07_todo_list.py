# To-Do List (tasks are saved in tasks.txt)
from pathlib import Path

FILE = Path("tasks.txt")

def load_tasks():
    if FILE.exists():
        return FILE.read_text(encoding="utf-8").splitlines()
    return []

def save_tasks(tasks):
    FILE.write_text("\\n".join(tasks), encoding="utf-8")

tasks = load_tasks()

while True:
    print("\\n1. View tasks  2. Add task  3. Delete task  4. Exit")
    choice = input("Choose: ").strip()

    if choice == "1":
        if not tasks:
            print("No tasks yet.")
        for number, task in enumerate(tasks, start=1):
            print(f"{number}. {task}")
    elif choice == "2":
        task = input("Enter a task: ").strip()
        if task:
            tasks.append(task)
            save_tasks(tasks)
            print("Task added.")
    elif choice == "3":
        for number, task in enumerate(tasks, start=1):
            print(f"{number}. {task}")
        try:
            number = int(input("Task number to delete: "))
            if 1 <= number <= len(tasks):
                removed = tasks.pop(number - 1)
                save_tasks(tasks)
                print("Deleted:", removed)
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a number.")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
