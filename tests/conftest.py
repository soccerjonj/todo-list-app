import pytest

from todo import create_app


@pytest.fixture
def app(tmp_path):
    """A fresh app backed by a throwaway SQLite file for each test."""
    application = create_app(database=str(tmp_path / "test.db"))
    application.config.update(TESTING=True)
    return application


@pytest.fixture
def client(app):
    return app.test_client()
