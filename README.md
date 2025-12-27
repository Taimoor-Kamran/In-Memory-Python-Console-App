# Evolution of Todo - Hackathon II Phase I

**Panaversity Hackathon II Submission**
**Phase I Complete - December 27, 2025**

## Overview

A pure console-based Todo application built for Hackathon II Phase I with 5 basic features:
- Add Task
- List Tasks (pretty formatted with [ ]/[X])
- Mark as Complete
- Update Task
- Delete Task

Developed using strict Spec-Driven Development with Claude Code, Spec-Kit Plus, custom subagents, and a reusable skill.

## Setup & Run

```bash
# Clone repo
git clone https://github.com/Taimoor-Kamran/In-Memory-Python-Console-App.git
cd In-Memory-Python-Console-App

# Setup with UV
uv venv
source .venv/bin/activate
uv python install 3.13

# Run the app
python run.py
```

## Commands

| Command | Description |
|---------|-------------|
| `add` | Add a new task (prompts for title and description) |
| `list` | Display all tasks with completion status |
| `complete <id>` | Mark a task as complete |
| `update <id>` | Update task title and/or description |
| `delete <id>` | Delete a task |
| `quit` | Exit the application |

## Example Session

```
Todo App - Phase I
Commands: add, list, update, delete, complete, quit

> add
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread
Task added successfully with ID 1

> list

--- Tasks ---
1. [ ] Buy groceries - Milk, eggs, bread
-------------

> complete 1
Task 1 marked as complete.

> list

--- Tasks ---
1. [X] Buy groceries - Milk, eggs, bread
-------------

> quit
Goodbye!
```

## Project Structure

```
.
├── src/
│   └── todo/
│       ├── __init__.py
│       ├── storage.py    # In-memory task storage
│       └── main.py       # CLI interface and commands
├── specs/                # Feature specifications
├── history/              # Prompt History Records (PHRs)
├── run.py                # Application entry point
└── README.md
```

## Phase I Constraints

- In-memory storage only (no database/files)
- Console interface only (no GUI/web)
- Python stdlib only (no external dependencies)
- Spec-Driven Development workflow enforced

## Author

Taimoor Kamran - Panaversity Hackathon II
