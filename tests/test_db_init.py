import pytest
from sqlalchemy import create_engine

import mail_analyzer.database.init_db as database_init
from mail_analyzer.database.exceptions import (
    DatabaseAlreadyExistsError,
)


def test_db_init_creates_database_and_rejects_existing_file(tmp_path, monkeypatch):
    database_file = tmp_path / "mail_analyzer.db"
    test_engine = create_engine(f"sqlite:///{database_file}")
    monkeypatch.setattr(database_init, "DATABASE_FILE", database_file)
    monkeypatch.setattr(database_init, "ensure_app_directories", lambda: None)
    monkeypatch.setattr(database_init, "engine", test_engine)

    try:
        database_init.init_db()

        assert database_file.exists()

        with pytest.raises(DatabaseAlreadyExistsError, match="already exists"):
            database_init.init_db()
    finally:
        test_engine.dispose()
