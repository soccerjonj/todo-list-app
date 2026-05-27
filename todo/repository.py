"""Database access for tasks. All queries are parameterized (?)."""

from .db import get_db

COLUMNS = "id, title, completed, created_at, due_date"


def list_tasks():
    """Return every task, oldest first."""
    db = get_db()
    return db.execute(f"SELECT {COLUMNS} FROM tasks ORDER BY id").fetchall()


def get_task(task_id):
    """Return one task by id, or None if it doesn't exist."""
    db = get_db()
    return db.execute(
        f"SELECT {COLUMNS} FROM tasks WHERE id = ?", (task_id,)
    ).fetchone()


def create_task(title, due_date):
    """Insert a task and return its new id."""
    db = get_db()
    cursor = db.execute(
        "INSERT INTO tasks (title, due_date) VALUES (?, ?)", (title, due_date)
    )
    db.commit()
    return cursor.lastrowid


def set_completed(task_id, completed):
    """Mark a task complete/incomplete. Returns rows changed (0 if not found)."""
    db = get_db()
    cursor = db.execute(
        "UPDATE tasks SET completed = ? WHERE id = ?",
        (1 if completed else 0, task_id),
    )
    db.commit()
    return cursor.rowcount


def update_title(task_id, title):
    """Rename a task. Returns rows changed (0 if not found)."""
    db = get_db()
    cursor = db.execute(
        "UPDATE tasks SET title = ? WHERE id = ?", (title, task_id)
    )
    db.commit()
    return cursor.rowcount


def delete_task(task_id):
    """Delete a task. Returns rows changed (0 if not found)."""
    db = get_db()
    cursor = db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    db.commit()
    return cursor.rowcount


def clear_completed():
    """Delete all completed tasks. Returns how many were removed."""
    db = get_db()
    cursor = db.execute("DELETE FROM tasks WHERE completed = 1")
    db.commit()
    return cursor.rowcount
