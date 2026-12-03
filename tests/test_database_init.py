"""Tests for database initialization."""

from pathlib import Path

from mail_analyzer.database.init_db import (
    init_db,
)


def test_db_init():
    """Verify database initialization creates the expected database file."""
    init_db()

    assert Path("data/mail_analyzer.db").exists()
