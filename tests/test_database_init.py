"""Tests for database initialization errors."""

import pytest

import mail_analyzer.database.init_db as database_init
from mail_analyzer.database.exceptions import (
    DatabaseAlreadyExistsError,
)


def test_db_init_rejects_existing_database(tmp_path, monkeypatch):
    """Verify initialization raises when the database file already exists."""
    database_file = tmp_path / "mail_analyzer.db"
    database_file.touch()

    monkeypatch.setattr(database_init, "DATABASE_FILE", database_file)
    monkeypatch.setattr(database_init, "ensure_app_directories", lambda: None)

    with pytest.raises(DatabaseAlreadyExistsError, match="already exists"):
        database_init.init_db()
