# Feature Specification: Add Task

**Feature Branch**: `add-task`
**Created**: 2025-12-27
**Status**: Draft
**Input**: User description: "Add Task feature for Phase I Todo console app"

## User Scenarios & Testing

### User Story 1 - Add Task with Title and Description (Priority: P1)

As a user running the console todo app, I want to add a new task with a title and optional description so that I can record my todos in memory.

**Why this priority**: This is the foundational feature that enables all other task operations. Without adding tasks, the app has no data to work with.

**Independent Test**: Can be fully tested by running the app, entering the `add` command, providing a title and optional description, and verifying the task appears in the list with the correct ID.

**User Flow**:

1. User enters `add` command at the main prompt
2. App prompts: `Enter task title: `
3. User enters title (required)
4. App prompts: `Enter task description (optional, press Enter to skip): `
5. User enters description or presses Enter
6. App displays: `Task added successfully with ID X`
7. Control returns to main command loop

**Acceptance Scenarios**:

1. **Given** the app is running and no tasks exist, **When** user enters `add` command, provides title "Buy groceries" and description "Milk, eggs, bread", **Then** a new task is created with ID 1, title "Buy groceries", description "Milk, eggs, bread", completed = False, and confirmation message is displayed.

2. **Given** the app has 3 existing tasks (IDs 1, 2, 3), **When** user adds a new task with title "Call mom" and no description, **Then** a new task is created with ID 4, description = "", and confirmation shows "Task added successfully with ID 4".

3. **Given** the app is running, **When** user enters `add` and provides empty title (just presses Enter), **Then** error message "Title cannot be empty. Task not added." is displayed and control returns to menu without creating a task.

---

### Edge Cases

- **First task**: When no tasks exist, the first task MUST receive ID = 1
- **Sequential IDs**: IDs MUST increment sequentially without gaps (1, 2, 3, ...)
- **Whitespace-only title**: If user enters only spaces/tabs for title, treat as empty and show error
- **Empty description**: User pressing Enter for description results in description = "" (empty string, not None)
- **Title trimming**: Leading/trailing whitespace SHOULD be stripped from title before validation
- **Description trimming**: Leading/trailing whitespace SHOULD be stripped from description

## Requirements

### Functional Requirements

- **FR-001**: System MUST prompt user for task title with message `Enter task title: `
- **FR-002**: System MUST prompt user for description with message `Enter task description (optional, press Enter to skip): `
- **FR-003**: System MUST validate that title is non-empty after stripping whitespace
- **FR-004**: System MUST display error "Title cannot be empty. Task not added." for empty/whitespace-only title
- **FR-005**: System MUST assign auto-incrementing ID starting from 1
- **FR-006**: System MUST set new task's `completed` field to `False`
- **FR-007**: System MUST append new task to global `tasks` list
- **FR-008**: System MUST display "Task added successfully with ID X" on success
- **FR-009**: System MUST return control to main command loop after add operation (success or failure)

### Key Entities

- **Task**: Dictionary with keys:
  - `id`: int (auto-increment, starting from 1)
  - `title`: str (required, non-empty)
  - `description`: str (optional, defaults to "")
  - `completed`: bool (default False)

### Data Model

```python
# Task structure
task = {
    "id": int,          # Auto-increment, starts at 1
    "title": str,       # Required, non-empty after strip()
    "description": str, # Optional, defaults to ""
    "completed": bool   # Default False
}

# Global storage
tasks: list[dict] = []
next_id: int = 1
```

## Success Criteria

### Measurable Outcomes

- **SC-001**: User can successfully add a task with title and description in under 10 seconds
- **SC-002**: All added tasks appear in the list with correct ID, title, description, and status
- **SC-003**: Empty title is rejected 100% of the time with appropriate error message
- **SC-004**: IDs are always sequential with no gaps or duplicates
- **SC-005**: App never crashes during add operation regardless of input

## Technical Notes

### Implementation Guidelines

- Use shared in-memory storage (`tasks = []` global list)
- No file I/O or persistence (Phase I constraint)
- Use `input()` for interactive prompts
- Strip whitespace from title and description before processing
- Type hints on all functions and parameters
- Docstrings for all functions
- Follow PEP 8 formatting

### Console Output Patterns

```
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
```

### Agent Collaboration

- **todo-domain-agent**: Validate business rules for task creation
- **python-cli-agent**: Recommend clean input patterns and prompt formatting
- **hackathon-review-agent**: Verify alignment with Phase I rubric

## Out of Scope

- Task persistence (file/database)
- Task categories or tags
- Due dates or priorities
- Bulk task addition
- Import from external sources
