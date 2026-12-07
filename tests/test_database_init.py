"""Tests for database initialization errors."""

import pytest
from sqlalchemy import create_engine

import mail_analyzer.database.init_db as database_init
from mail_analyzer.database.exceptions import (
    DatabaseAlreadyExistsError,
)


def test_db_init_rejects_existing_database(tmp_path, monkeypatch):
    """Verify initialization raises when the database file already exists."""
    database_file = tmp_path / "mail_analyzer.db"
    database_file.touch()
    test_engine = create_engine(f"sqlite:///{database_file}")

    monkeypatch.setattr(database_init, "ensure_app_directories", lambda: None)
    monkeypatch.setattr(database_init, "engine", test_engine)

    try:
        with pytest.raises(DatabaseAlreadyExistsError, match="already exists"):
            database_init.init_db()
    finally:
        test_engine.dispose()
