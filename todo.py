import json
import sys
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def add_task(description):
    tasks = load_tasks()
    task = {"id": len(tasks) + 1, "description": description, "done": False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"✓ Task added: {description}")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one with: python todo.py add \"your task\"")
        return
    for task in tasks:
        status = "✓" if task["done"] else "○"
        print(f"[{status}] {task['id']}. {task['description']}")

def complete_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == int(task_id):
            task["done"] = True
            save_tasks(tasks)
            print(f"✓ Task {task_id} marked as done")
            return
    print(f"Task {task_id} not found")

def delete_task(task_id):
    tasks = load_tasks()
    tasks = [t for t in tasks if t["id"] != int(task_id)]
    save_tasks(tasks)
    print(f"✓ Task {task_id} deleted")

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python todo.py add \"task description\"")
        print("  python todo.py list")
        print("  python todo.py done <id>")
        print("  python todo.py delete <id>")
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Please provide a task description")
        else:
            add_task(sys.argv[2])
    elif command == "list":
        list_tasks()
    elif command == "done":
        if len(sys.argv) < 3:
            print("Please provide a task id")
        else:
            complete_task(sys.argv[2])
    elif command == "delete":
        if len(sys.argv) < 3:
            print("Please provide a task id")
        else:
            delete_task(sys.argv[2])
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()