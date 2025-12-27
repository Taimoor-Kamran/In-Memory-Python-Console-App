"""Phase I Todo App - Console Interface.

This module provides the main entry point and command loop
for the in-memory Todo application.
"""

from .storage import tasks, get_next_id


def list_tasks() -> None:
    """Display all tasks with their status.

    Shows task ID, completion status, title, and description.
    Displays message if no tasks exist.
    """
    if not tasks:
        print("No tasks found.")
        return

    print("\n--- Tasks ---")
    for task in tasks:
        status = "[X]" if task["completed"] else "[ ]"
        desc = f" - {task['description']}" if task["description"] else ""
        print(f"{task['id']}. {status} {task['title']}{desc}")
    print("-------------")


def complete_task(task_id: int) -> None:
    """Mark a task as complete by ID.

    Args:
        task_id: The ID of the task to mark complete.
    """
    for task in tasks:
        if task["id"] == task_id:
            if task["completed"]:
                print(f"Task {task_id} is already complete.")
            else:
                task["completed"] = True
                print(f"Task {task_id} marked as complete.")
            return
    print(f"Task {task_id} not found.")


def update_task(task_id: int) -> None:
    """Update a task's title and/or description by ID.

    Args:
        task_id: The ID of the task to update.
    """
    for task in tasks:
        if task["id"] == task_id:
            print(f"Current title: {task['title']}")
            new_title = input("Enter new title (press Enter to keep current): ").strip()
            if new_title:
                task["title"] = new_title

            print(f"Current description: {task['description'] or '(none)'}")
            new_desc = input("Enter new description (press Enter to keep current): ").strip()
            if new_desc:
                task["description"] = new_desc

            print(f"Task {task_id} updated.")
            return
    print(f"Task {task_id} not found.")


def delete_task(task_id: int) -> None:
    """Delete a task by ID.

    Args:
        task_id: The ID of the task to delete.
    """
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(i)
            print(f"Task {task_id} deleted.")
            return
    print(f"Task {task_id} not found.")


def add_task() -> None:
    """Prompt user for task details and add to storage.

    Prompts for title (required) and description (optional).
    Validates title is non-empty after stripping whitespace.
    Creates task with auto-incremented ID and appends to global tasks list.
    """
    # Prompt for title
    title = input("Enter task title: ").strip()

    # Validate title - must be non-empty
    if not title:
        print("Title cannot be empty. Task not added.")
        return

    # Prompt for description (optional)
    description = input("Enter task description (optional, press Enter to skip): ").strip()

    # Create task with next available ID
    task_id = get_next_id()
    task = {
        "id": task_id,
        "title": title,
        "description": description,
        "completed": False
    }

    # Add to global storage
    tasks.append(task)

    # Confirm success
    print(f"Task added successfully with ID {task_id}")


def main() -> None:
    """Main application loop.

    Displays welcome message and processes user commands until quit.
    Supported commands: add, list, update, delete, complete, quit.
    """
    print("Todo App - Phase I")
    print("Commands: add, list, update, delete, complete, quit")

    while True:
        command = input("\n> ").strip().lower()

        if command == "quit":
            print("Goodbye!")
            break
        elif command == "add":
            add_task()
        elif command == "list":
            list_tasks()
        elif command == "update" or command.startswith("update "):
            try:
                task_id = int(command.split(" ", 1)[1])
                update_task(task_id)
            except (ValueError, IndexError):
                print("Usage: update <id>")
        elif command == "delete" or command.startswith("delete "):
            try:
                task_id = int(command.split(" ", 1)[1])
                delete_task(task_id)
            except (ValueError, IndexError):
                print("Usage: delete <id>")
        elif command == "complete" or command.startswith("complete "):
            try:
                task_id = int(command.split(" ", 1)[1])
                complete_task(task_id)
            except (ValueError, IndexError):
                print("Usage: complete <id>")
        else:
            print("Unknown command. Try: add, list, update, delete, complete, quit")


if __name__ == "__main__":
    main()
