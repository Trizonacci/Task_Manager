# =========================
# CLI Task Manager
# =========================

FILE_NAME = "tasks.txt"

def load_tasks():
    tasks = {}
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                name, status = line.strip().split(",")
                tasks[name] = status
    except FileNotFoundError:
        pass
    return tasks

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for name, status in tasks.items():
            file.write(f"{name},{status}\n")

def add_task(tasks):
    name = input("Enter task name: ").strip()
    if not name:
        print("Task name cannot be empty. ")
        return 
    tasks[name] = "pending"

def mark_task_done(tasks):
    name = input("Enter task name to mark as done: ").strip()
    if name in tasks:
        tasks[name] = "done"
    else:
        print("Task not found")

def print_tasks(tasks):
    if not tasks:
        print("No tasks found")
        return
    
    print("\nTasks:")
    for name, status in tasks.items():
        print(f"- {name}: {status}")
    
# ---------- Main Program ----------

tasks = load_tasks()

while True:
    print("\nChoose an option:")
    print("1. Add task")
    print("2. Mark task as done")
    print("3. View tasks")
    print("4. Exit")

    choice = input("Enter choice (1-4): ").strip()

    if choice == "1":
        add_task(tasks)
        save_tasks(tasks)

    elif choice == "2":
        mark_task_done(tasks)
        save_tasks(tasks)

    elif choice == "3":
        print_tasks(tasks)

    elif choice == "4":
        save_tasks(tasks)
        print("Goodbye.")
        break

    else:
        print("Invalid choice. Please select 1-4.")
