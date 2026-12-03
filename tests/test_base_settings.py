"""Tests for base database settings."""

from mail_analyzer.config import (
    load_base_settings,
)


def test_default_db_url():
    """Check that base settings provide a database URL."""
    settings = load_base_settings()

    assert settings.database_url is not None
