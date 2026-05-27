def add_task(client, title="Task", due_date="", filter="all"):
    return client.post(
        "/add",
        data={"title": title, "due_date": due_date, "filter": filter},
        follow_redirects=True,
    )


def test_index_empty(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"Nothing here yet" in res.data


def test_add_task_appears_in_list(client):
    res = add_task(client, "Buy milk")
    assert res.status_code == 200
    assert b"Buy milk" in res.data


def test_add_with_due_date(client):
    res = add_task(client, "Ship it", due_date="2026-07-01")
    assert b"Ship it" in res.data
    assert b"Jul 1" in res.data  # pretty-printed due date


def test_add_empty_title_is_rejected(client):
    res = add_task(client, "   ")
    assert b"cannot be empty" in res.data


def test_add_invalid_date_is_rejected(client):
    res = add_task(client, "ok", due_date="2026-02-31")
    assert b"valid date" in res.data


def test_toggle_marks_complete(client):
    add_task(client, "Toggle me")
    res = client.post("/toggle/1", data={"filter": "all"}, follow_redirects=True)
    assert res.status_code == 200
    assert b"task-item completed" in res.data


def test_toggle_missing_returns_404(client):
    res = client.post("/toggle/999", data={"filter": "all"})
    assert res.status_code == 404


def test_edit_changes_title(client):
    add_task(client, "Old name")
    res = client.post(
        "/edit/1", data={"title": "New name", "filter": "all"}, follow_redirects=True
    )
    assert b"New name" in res.data
    assert b"Old name" not in res.data


def test_edit_empty_title_is_rejected(client):
    add_task(client, "Keep me")
    res = client.post(
        "/edit/1", data={"title": "  ", "filter": "all"}, follow_redirects=True
    )
    assert b"cannot be empty" in res.data
    assert b"Keep me" in res.data


def test_edit_missing_returns_404(client):
    res = client.post("/edit/999", data={"title": "x", "filter": "all"})
    assert res.status_code == 404


def test_delete_removes_task(client):
    add_task(client, "Remove me")
    res = client.post("/delete/1", data={"filter": "all"}, follow_redirects=True)
    assert b"Remove me" not in res.data


def test_delete_missing_returns_404(client):
    res = client.post("/delete/999", data={"filter": "all"})
    assert res.status_code == 404


def test_filter_active_and_completed(client):
    add_task(client, "Active task")
    add_task(client, "Done task")
    client.post("/toggle/2", data={"filter": "all"})  # complete "Done task"

    active = client.get("/?filter=active")
    assert b"Active task" in active.data
    assert b"Done task" not in active.data

    completed = client.get("/?filter=completed")
    assert b"Done task" in completed.data
    assert b"Active task" not in completed.data


def test_remaining_count(client):
    add_task(client, "A")
    add_task(client, "B")
    client.post("/toggle/1", data={"filter": "all"})  # complete one of two
    res = client.get("/")
    assert b"1 task remaining" in res.data


def test_clear_completed_removes_only_completed(client):
    add_task(client, "Keep")
    add_task(client, "Done")
    client.post("/toggle/2", data={"filter": "all"})  # complete "Done"

    res = client.post("/clear-completed", data={"filter": "all"}, follow_redirects=True)
    assert b"Done" not in res.data
    assert b"Keep" in res.data
