CREATE TABLE IF NOT EXISTS tasks (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    title      TEXT    NOT NULL,
    completed  INTEGER NOT NULL DEFAULT 0,        -- 0 = active, 1 = done
    created_at TEXT    NOT NULL DEFAULT (datetime('now')),
    due_date   TEXT                               -- 'YYYY-MM-DD' or NULL
);
