# Implementation Plan: Add Task

**Branch**: `add-task` | **Date**: 2025-12-27 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/add-task/spec.md`

## Summary

Implement the Add Task feature for the Phase I Todo console app. Users enter `add` command, provide title (required) and description (optional), and a new task is appended to the in-memory global list with an auto-incremented ID.

## Technical Context

| Aspect | Decision |
|--------|----------|
| **Language/Version** | Python 3.13+ |
| **Dependencies** | None (stdlib only) |
| **Storage** | In-memory global list of dicts |
| **Testing** | Manual console testing |
| **Target Platform** | Console/CLI |
| **Project Type** | Single project |

## Constitution Check

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Spec-Driven Development | ✅ | Spec approved, proceeding to plan |
| II. No Manual Coding | ✅ | Will generate via /sp.tasks → /sp.implement |
| III. Clean Code Standards | ✅ | Type hints, docstrings, PEP 8 |
| IV. In-Memory Storage Only | ✅ | Global `tasks` list, no persistence |
| V. Console Interface Only | ✅ | `input()` prompts only |
| VI. Modularity | ✅ | Separate storage, add_task function |
| VII. Simplicity & YAGNI | ✅ | Minimal implementation |

## Project Structure

### Source Code

```text
src/
└── todo/
    ├── __init__.py      # Package marker
    ├── main.py          # Entry point with main loop
    └── storage.py       # Global tasks list and ID management
```

**Structure Decision**: Single `src/todo/` package with two modules:
- `storage.py` - Shared state (tasks list, next_id, helper functions)
- `main.py` - CLI loop and feature functions (add_task, etc.)

## Module Design

### Module 1: `storage.py` - Data Layer

**Purpose**: Centralized in-memory storage and ID management

```python
# Global storage
tasks: list[dict] = []
_next_id: int = 1

def get_next_id() -> int:
    """Return next available ID and increment counter."""
    global _next_id
    current = _next_id
    _next_id += 1
    return current

def add_task_to_storage(task: dict) -> None:
    """Append task to global tasks list."""
    tasks.append(task)
```

### Module 2: `main.py` - CLI Layer

**Purpose**: User interaction and command handling

```python
def add_task() -> None:
    """Interactive add task flow: prompt → validate → create → confirm."""
    # 1. Prompt for title
    # 2. Validate (non-empty after strip)
    # 3. Prompt for description
    # 4. Create task dict
    # 5. Add to storage
    # 6. Display confirmation

def main() -> None:
    """Main command loop."""
    # while True loop with command dispatch
```

## Step-by-Step Implementation Flow

### Add Task Flow

```
┌─────────────────────────────────────────────────────────┐
│  User enters "add" command                              │
└─────────────────────┬───────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────┐
│  Prompt: "Enter task title: "                           │
│  Read input, strip whitespace                           │
└─────────────────────┬───────────────────────────────────┘
                      ▼
              ┌───────────────┐
              │ Title empty?  │
              └───────┬───────┘
                      │
         ┌────────────┴────────────┐
         ▼                         ▼
    [YES: Empty]              [NO: Valid]
         │                         │
         ▼                         ▼
┌─────────────────┐   ┌─────────────────────────────────┐
│ Print error:    │   │ Prompt: "Enter task description │
│ "Title cannot   │   │ (optional, press Enter to       │
│ be empty..."    │   │ skip): "                        │
│ Return to menu  │   │ Read input, strip whitespace    │
└─────────────────┘   └─────────────────┬───────────────┘
                                        ▼
                      ┌─────────────────────────────────┐
                      │ Create task dict:               │
                      │ - id = get_next_id()            │
                      │ - title = stripped_title        │
                      │ - description = stripped_desc   │
                      │ - completed = False             │
                      └─────────────────┬───────────────┘
                                        ▼
                      ┌─────────────────────────────────┐
                      │ add_task_to_storage(task)       │
                      └─────────────────┬───────────────┘
                                        ▼
                      ┌─────────────────────────────────┐
                      │ Print: "Task added successfully │
                      │ with ID X"                      │
                      │ Return to menu                  │
                      └─────────────────────────────────┘
```

## Function Specifications

### `storage.py`

| Function | Signature | Purpose |
|----------|-----------|---------|
| `get_next_id` | `() -> int` | Return next ID, increment counter |
| `add_task_to_storage` | `(task: dict) -> None` | Append task to global list |

### `main.py`

| Function | Signature | Purpose |
|----------|-----------|---------|
| `add_task` | `() -> None` | Interactive add flow |
| `main` | `() -> None` | Main command loop |

## Console I/O Specification

### Prompts

| Prompt | Text |
|--------|------|
| Title | `Enter task title: ` |
| Description | `Enter task description (optional, press Enter to skip): ` |

### Messages

| Scenario | Message |
|----------|---------|
| Success | `Task added successfully with ID {id}` |
| Empty title | `Title cannot be empty. Task not added.` |

## Input Handling

```python
# Title handling
title = input("Enter task title: ").strip()
if not title:
    print("Title cannot be empty. Task not added.")
    return

# Description handling
description = input("Enter task description (optional, press Enter to skip): ").strip()
```

## Task Data Structure

```python
task = {
    "id": int,          # From get_next_id()
    "title": str,       # User input, stripped
    "description": str, # User input, stripped (may be "")
    "completed": False  # Always False for new tasks
}
```

## Integration with Main Loop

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
            add_task()  # ← Add Task integration point
        # ... other commands ...
        else:
            print("Unknown command.")
```

## Agent Collaboration Summary

| Agent | Confirmation |
|-------|--------------|
| **todo-domain-agent** | ✅ Business rules complete. All edge cases covered. |
| **python-cli-agent** | ✅ Clean patterns: strip() on input, early return, clear prompts |
| **hackathon-review-agent** | ✅ LOW RISK. Perfect Phase I alignment. Demo-friendly. |

## Complexity Tracking

> **No violations** - Implementation follows all constitution principles.

## Out of Scope (Deferred)

- Title/description length limits (accept unlimited for Phase I)
- Special character handling (accept all for Phase I)
- Duplicate task detection (not required)
- Input cancellation (Ctrl+C handling)

## Ready for Tasks

This plan is ready for breakdown into atomic implementation tasks via `/sp.tasks`.
