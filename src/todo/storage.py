"""In-memory storage for Phase I Todo app.

This module provides the central data store for tasks.
All tasks are stored in a global list and lost on application exit.

Task structure:
    {
        "id": int,           # Auto-increment, starts at 1
        "title": str,        # Required, non-empty
        "description": str,  # Optional, may be empty
        "completed": bool    # Default False
    }
"""

# Global task storage - list of task dictionaries
tasks: list[dict] = []

# Private counter for auto-increment IDs
_next_id: int = 1


def get_next_id() -> int:
    """Return next available ID and increment counter.

    Returns:
        int: The next sequential task ID (starts at 1).
    """
    global _next_id
    current = _next_id
    _next_id += 1
    return current
