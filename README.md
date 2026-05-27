# To-Do List

A full-stack to-do list app built with Flask and SQLite. Add tasks (with optional
due dates), mark them complete, edit, delete, filter by status, and clear completed
tasks. Everything is stored in a database, so it persists across restarts.

## Features

- Add, complete, edit, and delete tasks
- Completed tasks are struck through with a green check
- Filter by All / Active / Completed
- "N tasks remaining" count
- Clear all completed tasks at once
- Optional due dates, with overdue tasks highlighted

## Stack

- **Flask** with server-rendered Jinja templates — no separate frontend framework
- **SQLite** (Python's built-in `sqlite3`) for persistence, using parameterized queries
- **pytest** for the test suite

## Running locally

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5001. The database is created automatically on first run.

## Tests

```bash
pytest
```

## Project structure

```
app.py                   entry point
todo/
  __init__.py            app factory (create_app)
  db.py / schema.sql     database connection + tasks table
  repository.py          all SQL queries
  validation.py          title + due-date validation
  routes.py              request handlers
  templates/index.html   page markup
  static/style.css       styling
tests/                   pytest suite (validation + routes)
```

## Notes

- Single user; no authentication.
- Server-rendered, so the page reloads on each action — fine for an app this size.
- Invalid input (empty title, bad date) is rejected; acting on a missing task returns 404.
