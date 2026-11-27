"""A small command-line to-do list that saves tasks to JSON."""

import json
from pathlib import Path


TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    """Load saved tasks, or return an empty list for a new user."""
    if not TASKS_FILE.exists():
        return []

    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        print("The task file could not be read. Starting with an empty list.")
        return []


def save_tasks(tasks):
    """Save the current task list."""
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def display_tasks(tasks):
    """Display numbered tasks and their completion status."""
    if not tasks:
        print("No tasks found.")
        return

    print("\nYour to-do list:")
    for index, task in enumerate(tasks, start=1):
        status = "✓" if task["completed"] else "✗"
        print(f"{index}. [{status}] {task['title']}")


def choose_task(tasks, action):
    """Return a valid task index, or None when selection is not possible."""
    if not tasks:
        print("No tasks are available.")
        return None

    display_tasks(tasks)
    try:
        index = int(input(f"Enter task number to {action}: ")) - 1
    except ValueError:
        print("Please enter a number.")
        return None

    if 0 <= index < len(tasks):
        return index

    print("Invalid task number.")
    return None


def main():
    """Run the to-do list menu."""
    tasks = load_tasks()

    while True:
        print("\n--- TO-DO LIST MENU ---")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task as complete")
        print("4. Delete task")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            display_tasks(tasks)
        elif choice == "2":
            title = input("Enter task title: ").strip()
            if title:
                tasks.append({"title": title, "completed": False})
                save_tasks(tasks)
                print("Task added.")
            else:
                print("A task title cannot be empty.")
        elif choice == "3":
            index = choose_task(tasks, "mark as complete")
            if index is not None:
                tasks[index]["completed"] = True
                save_tasks(tasks)
                print("Task marked as complete.")
        elif choice == "4":
            index = choose_task(tasks, "delete")
            if index is not None:
                removed_task = tasks.pop(index)
                save_tasks(tasks)
                print(f"Deleted task: {removed_task['title']}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
