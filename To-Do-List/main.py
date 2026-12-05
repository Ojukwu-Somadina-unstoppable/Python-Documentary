import os

FILENAME = "text_based.txt"
tasks = []

if os.path.exists(FILENAME):
    with open(FILENAME, "r") as file:
        tasks = file.read().splitlines()

def show_menu():
    print("\n==== TO-DO LIST ====")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Edit task")
    print("5. Exit")

def add_task():
    task = input("Enter a new task: ").strip()
    if not task:
        print("Task cannot be empty.")
        return

    if task in tasks:
        print("Duplicate task. It already exists!")
        return

    tasks.append(task)
    with open(FILENAME, "a") as file:
        file.write(task + "\n")
    print("Task added successfully!")

def show_tasks():
    if not tasks:
        print("No tasks yet.")
    else:
        print("\nYour tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def remove_task():
    if not tasks:
        print("No tasks to remove.")
        return
    show_tasks()
    try:
        task_num = int(input("Enter the task number to remove: "))
        removed = tasks.pop(task_num - 1)
        print(f"Removed task: {removed}")

        with open(FILENAME, "w") as file:
            for task in tasks:
                file.write(task + "\n")
    except (ValueError, IndexError):
        print("Invalid task number.")
        
def edit_task():
    if not tasks:
        print("No tasks to edit.")
        return
    show_tasks()
    try:
        task_num = int(input("Enter the task number to edit: "))
        current_task = tasks[task_num - 1]
        print(f"Current task: {current_task}")
        new_task = input("Enter the new task description: ").strip()
        if new_task:
            tasks[task_num - 1] = new_task
            with open(FILENAME, "w") as file:
                for task in tasks:
                    file.write(task + "\n")
            print("Task updated successfully!")
        else:
            print("Task cannot be empty.")
    except (ValueError, IndexError):
        print("Invalid task number.")

def confirm_exit():
    confirm = input("Confirm exit? (yes/no): ").strip().lower()
    return confirm in ["yes", "y"]

while True:
    show_menu()
    choice = input("Enter your choice (1-5): ").strip()

    if choice == '1':
        add_task()
    elif choice == '2':
        show_tasks()
    elif choice == '3':
        remove_task()
    elif choice == '4':
        edit_task()
    elif choice == '5':
        if confirm_exit():
            print("Goodbye! ")
            break
        else:
            print("Exit cancelled.")
    else:
        print("Invalid choice. Please enter a number from 1 to 5.")
