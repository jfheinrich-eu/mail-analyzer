import pytest
from sqlalchemy import create_engine, inspect

import mail_analyzer.config as app_config
import mail_analyzer.database.init_db as database_init
from mail_analyzer.database.exceptions import (
    DatabaseAlreadyExistsError,
)


def test_db_init_creates_database_and_rejects_existing_file(tmp_path, monkeypatch):
    database_file = tmp_path / "mail_analyzer.db"
    test_engine = create_engine(f"sqlite:///{database_file}")
    other_database_file = tmp_path / "configured-elsewhere.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{other_database_file}")
    monkeypatch.setattr(database_init, "ensure_app_directories", lambda: None)
    monkeypatch.setattr(database_init, "engine", test_engine)

    try:
        database_init.init_db()

        assert database_file.exists()

        with pytest.raises(DatabaseAlreadyExistsError, match="already exists"):
            database_init.init_db()
    finally:
        test_engine.dispose()


def test_db_init_refuses_force_for_non_file_database(tmp_path, monkeypatch):
    database_file = tmp_path / "existing-default.db"
    database_file.touch()
    test_engine = create_engine("sqlite:///:memory:")
    monkeypatch.setattr(app_config, "DATABASE_FILE", database_file)
    monkeypatch.setattr(database_init, "ensure_app_directories", lambda: None)
    monkeypatch.setattr(database_init, "engine", test_engine)
    monkeypatch.setattr("builtins.input", lambda _prompt: "overwrite")

    try:
        with pytest.raises(
            database_init.ConfigurationError,
            match="file-backed SQLite",
        ):
            database_init.init_db(force=True)

        assert database_file.exists()
    finally:
        test_engine.dispose()


@pytest.mark.parametrize("force", [False, True])
def test_db_init_rejects_file_uri_without_opening_it(tmp_path, monkeypatch, force):
    database_file = tmp_path / "existing.db"
    database_file.write_bytes(b"untouched")
    test_engine = create_engine(f"sqlite:///{database_file.as_uri()}?uri=true")

    def unexpected_call(*args):
        pytest.fail("A file URI must be rejected before connecting or prompting")

    monkeypatch.setattr(database_init, "engine", test_engine)
    monkeypatch.setattr(database_init, "ensure_app_directories", unexpected_call)
    monkeypatch.setattr("builtins.input", unexpected_call)
    monkeypatch.setattr(test_engine, "connect", unexpected_call)

    try:
        with pytest.raises(app_config.ConfigurationError, match="SQLite file URIs"):
            database_init.init_db(force=force)

        assert database_file.read_bytes() == b"untouched"
    finally:
        test_engine.dispose()


def test_db_init_force_recreates_file_with_reused_engine(tmp_path, monkeypatch):
    database_file = tmp_path / "mail_analyzer.db"
    test_engine = create_engine(f"sqlite:///{database_file}")
    monkeypatch.setattr(database_init, "ensure_app_directories", lambda: None)
    monkeypatch.setattr(database_init, "engine", test_engine)

    try:
        assert database_init.init_db()
        with test_engine.begin() as connection:
            connection.exec_driver_sql("CREATE TABLE old_data (id INTEGER)")

        monkeypatch.setattr("builtins.input", lambda _prompt: "no")
        assert not database_init.init_db(force=True)
        assert "old_data" in inspect(test_engine).get_table_names()

        monkeypatch.setattr("builtins.input", lambda _prompt: "overwrite")
        assert database_init.init_db(force=True)
        assert database_file.is_file()
        assert set(inspect(test_engine).get_table_names()) == {
            "accounts",
            "messages",
            "senders",
        }
    finally:
        test_engine.dispose()
