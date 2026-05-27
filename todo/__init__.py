from datetime import datetime
from pathlib import Path

from flask import Flask

from . import db, routes


def create_app(database: str | None = None) -> Flask:
    """Build the Flask app. `database` overrides the SQLite path (used by tests)."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "dev-secret-change-me"  # signs flash-message cookies

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    app.config["DATABASE"] = database or str(Path(app.instance_path) / "todo.db")

    db.init_app(app)
    app.register_blueprint(routes.bp)
    app.jinja_env.filters["pretty_date"] = _pretty_date

    with app.app_context():
        db.init_db()

    return app


def _pretty_date(iso: str) -> str:
    """Format '2026-07-01' as 'Jul 1'."""
    parsed = datetime.strptime(iso, "%Y-%m-%d")
    return f"{parsed.strftime('%b')} {parsed.day}"
