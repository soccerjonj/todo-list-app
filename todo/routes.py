"""Request handlers, one per URL."""

from datetime import date

from flask import (
    Blueprint,
    abort,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from . import repository
from .validation import ValidationError, validate_due_date, validate_title

bp = Blueprint("tasks", __name__)

FILTERS = ("all", "active", "completed")


def _current_filter():
    """Current filter from the request, defaulting to 'all'."""
    value = request.values.get("filter", "all")
    return value if value in FILTERS else "all"


@bp.route("/")
def index():
    status = _current_filter()
    editing = request.args.get("edit", type=int)  # the row being edited, if any

    tasks = repository.list_tasks()
    remaining = sum(1 for t in tasks if not t["completed"])
    completed_count = len(tasks) - remaining

    if status == "active":
        visible = [t for t in tasks if not t["completed"]]
    elif status == "completed":
        visible = [t for t in tasks if t["completed"]]
    else:
        visible = tasks

    return render_template(
        "index.html",
        visible=visible,
        status=status,
        editing=editing,
        remaining=remaining,
        completed_count=completed_count,
        today=date.today().isoformat(),
    )


@bp.route("/add", methods=["POST"])
def add():
    status = _current_filter()
    try:
        title = validate_title(request.form.get("title"))
        due_date = validate_due_date(request.form.get("due_date"))
    except ValidationError as error:
        flash(str(error))
        return redirect(url_for("tasks.index", filter=status))

    repository.create_task(title, due_date)
    return redirect(url_for("tasks.index", filter=status))


@bp.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    status = _current_filter()
    task = repository.get_task(task_id)
    if task is None:
        abort(404)
    repository.set_completed(task_id, not task["completed"])
    return redirect(url_for("tasks.index", filter=status))


@bp.route("/edit/<int:task_id>", methods=["POST"])
def edit(task_id):
    status = _current_filter()
    try:
        title = validate_title(request.form.get("title"))
    except ValidationError as error:
        flash(str(error))
        return redirect(url_for("tasks.index", filter=status, edit=task_id))

    if repository.update_title(task_id, title) == 0:
        abort(404)
    return redirect(url_for("tasks.index", filter=status))


@bp.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    status = _current_filter()
    if repository.delete_task(task_id) == 0:
        abort(404)
    return redirect(url_for("tasks.index", filter=status))


@bp.route("/clear-completed", methods=["POST"])
def clear_completed():
    status = _current_filter()
    repository.clear_completed()
    return redirect(url_for("tasks.index", filter=status))
