import pytest

from todo.validation import (
    MAX_TITLE_LENGTH,
    ValidationError,
    validate_due_date,
    validate_title,
)


def test_title_is_trimmed():
    assert validate_title("  Buy milk  ") == "Buy milk"


def test_title_rejects_empty():
    with pytest.raises(ValidationError):
        validate_title("   ")


def test_title_rejects_none():
    with pytest.raises(ValidationError):
        validate_title(None)


def test_title_rejects_too_long():
    with pytest.raises(ValidationError):
        validate_title("a" * (MAX_TITLE_LENGTH + 1))


def test_due_date_blank_becomes_none():
    assert validate_due_date("") is None
    assert validate_due_date(None) is None


def test_due_date_accepts_valid():
    assert validate_due_date("2026-07-01") == "2026-07-01"


def test_due_date_rejects_bad_format():
    with pytest.raises(ValidationError):
        validate_due_date("07/01/2026")


def test_due_date_rejects_impossible_date():
    with pytest.raises(ValidationError):
        validate_due_date("2026-02-31")
