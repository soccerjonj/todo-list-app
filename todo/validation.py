"""Input validation. Returns a clean value or raises ValidationError."""

from datetime import datetime

MAX_TITLE_LENGTH = 500


class ValidationError(Exception):
    pass


def validate_title(raw):
    """Return a trimmed title, or raise if missing/empty/too long."""
    if raw is None:
        raise ValidationError("Title is required.")
    title = raw.strip()
    if not title:
        raise ValidationError("Title cannot be empty.")
    if len(title) > MAX_TITLE_LENGTH:
        raise ValidationError(
            f"Title cannot exceed {MAX_TITLE_LENGTH} characters."
        )
    return title


def validate_due_date(raw):
    """Return a 'YYYY-MM-DD' string, or None when blank. Raise if the date is
    malformed or not a real calendar date (e.g. 2026-02-31)."""
    if raw is None or raw.strip() == "":
        return None
    value = raw.strip()
    try:
        datetime.strptime(value, "%Y-%m-%d")  # also rejects impossible dates
    except ValueError:
        raise ValidationError("Due date must be a valid date (YYYY-MM-DD).")
    return value
