# Tasks: Add Task

**Input**: Design documents from `specs/add-task/`
**Prerequisites**: plan.md (required), spec.md (required)
**Approach**: Simplified based on hackathon-review-agent feedback - direct operations, minimal abstraction

## Task Summary

| ID | Description | File | Traces To |
|----|-------------|------|-----------|
| T001 | Create project structure and storage module | `src/todo/` | FR-005, FR-007 |
| T002 | Implement add_task() interactive function | `main.py` | FR-001 to FR-009 |
| T003 | Implement main loop with add command | `main.py` | FR-009 |

---

## Phase 1: Setup

### T001 - Create project structure and storage module

**Goal**: Establish project structure with shared in-memory storage

**Files to create**:
- `src/todo/__init__.py` - Package marker (empty)
- `src/todo/storage.py` - Global tasks list and ID counter

**Implementation**:

```python
# src/todo/storage.py
"""In-memory storage for Phase I Todo app."""

tasks: list[dict] = []
_next_id: int = 1


def get_next_id() -> int:
    """Return next available ID and increment counter."""
    global _next_id
    current = _next_id
    _next_id += 1
    return current
```

**Acceptance Criteria**:
- [ ] `src/todo/` directory exists
- [ ] `__init__.py` exists (can be empty)
- [ ] `storage.py` has `tasks` list and `get_next_id()` function
- [ ] `get_next_id()` returns 1 on first call, 2 on second, etc.

**Traces to**: FR-005 (auto-increment ID), FR-007 (global tasks list)

---

## Phase 2: Add Task Feature

### T002 - Implement add_task() interactive function

**Goal**: Create the interactive add task flow with prompts, validation, and confirmation

**File**: `src/todo/main.py`

**Implementation**:

```python
# src/todo/main.py
"""Phase I Todo App - Console Interface."""

from todo.storage import tasks, get_next_id


def add_task() -> None:
    """Prompt user for task details and add to storage.

    Prompts for title (required) and description (optional).
    Validates title is non-empty after stripping whitespace.
    """
    # Prompt for title
    title = input("Enter task title: ").strip()

    # Validate title
    if not title:
        print("Title cannot be empty. Task not added.")
        return

    # Prompt for description
    description = input("Enter task description (optional, press Enter to skip): ").strip()

    # Create and store task
    task_id = get_next_id()
    task = {
        "id": task_id,
        "title": title,
        "description": description,
        "completed": False
    }
    tasks.append(task)

    # Confirm
    print(f"Task added successfully with ID {task_id}")
```

**Acceptance Criteria**:
- [ ] Prompts "Enter task title: " and reads input
- [ ] Strips whitespace from title
- [ ] Shows "Title cannot be empty. Task not added." for empty/whitespace title
- [ ] Prompts "Enter task description (optional, press Enter to skip): "
- [ ] Creates task dict with id, title, description, completed=False
- [ ] Appends task directly to `tasks` list (no helper function)
- [ ] Shows "Task added successfully with ID X"

**Traces to**: FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008

---

### T003 - Implement main loop with add command

**Goal**: Create the main command loop that dispatches to add_task()

**File**: `src/todo/main.py` (append to existing)

**Implementation**:

```python
def main() -> None:
    """Main application loop."""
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
            print("List feature coming soon...")
        elif command.startswith("update "):
            print("Update feature coming soon...")
        elif command.startswith("delete "):
            print("Delete feature coming soon...")
        elif command.startswith("complete "):
            print("Complete feature coming soon...")
        else:
            print("Unknown command. Try: add, list, update, delete, complete, quit")


if __name__ == "__main__":
    main()
```

**Acceptance Criteria**:
- [ ] Shows welcome message and available commands
- [ ] Prompts with "> " for command input
- [ ] Recognizes "add" command and calls add_task()
- [ ] Recognizes "quit" command and exits with "Goodbye!"
- [ ] Shows placeholder messages for other commands
- [ ] Shows "Unknown command..." for invalid input
- [ ] Loop continues after each command (except quit)

**Traces to**: FR-009 (return to main loop)

---

## Execution Order

```
T001 (Setup) → T002 (add_task function) → T003 (main loop)
```

All tasks are sequential - each depends on the previous.

---

## Console Test Script

After all tasks complete, test with:

```
$ python -m todo.main

Todo App - Phase I
Commands: add, list, update, delete, complete, quit

> add
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread
Task added successfully with ID 1

> add
Enter task title:
Title cannot be empty. Task not added.

> add
Enter task title: Call mom
Enter task description (optional, press Enter to skip):
Task added successfully with ID 2

> quit
Goodbye!
```

---

## Simplification Notes

Based on hackathon-review-agent feedback:
- ✅ Eliminated `add_task_to_storage()` helper - direct `tasks.append()` instead
- ✅ Kept `storage.py` minimal (just tasks list + get_next_id)
- ✅ Reduced to 3 atomic tasks from 5
- ✅ Demo-friendly: "tasks stored in list, add_task prompts and appends"

---

## Files Created

```
src/
└── todo/
    ├── __init__.py      # T001: Empty package marker
    ├── storage.py       # T001: tasks list + get_next_id()
    └── main.py          # T002+T003: add_task() + main()
```
