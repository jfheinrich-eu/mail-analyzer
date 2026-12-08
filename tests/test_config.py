import os
import subprocess
import sys
from pathlib import Path

import pytest

from mail_analyzer import config
from mail_analyzer.config import (
    ConfigurationError,
    get_database_file,
    get_database_url,
    load_base_settings,
    load_graph_settings,
)


def test_load_settings_success(
    monkeypatch,
):
    monkeypatch.setenv("CLIENT_ID", "client")

    monkeypatch.setenv("TENANT_ID", "tenant")

    settings = load_graph_settings()

    assert settings.client_id == "client"
    assert settings.tenant_id == "tenant"


def test_import_does_not_create_app_directories(
    tmp_path,
):
    app_home = tmp_path / "app"
    env = os.environ.copy()
    env["MAIL_ANALYZER_HOME"] = str(app_home)
    env["PYTHONPATH"] = str(Path(__file__).resolve().parents[1] / "src")

    subprocess.run(
        [sys.executable, "-c", "import mail_analyzer.config"],
        check=True,
        cwd=tmp_path,
        env=env,
    )

    assert not app_home.exists()


def test_ensure_app_directories_creates_user_directories(
    monkeypatch,
    tmp_path,
):
    app_home = tmp_path / "app"
    data_dir = tmp_path / "data"
    log_dir = tmp_path / "logs"
    report_dir = tmp_path / "reports"
    monkeypatch.setattr(config, "APP_HOME", app_home)
    monkeypatch.setattr(config, "DATA_DIR", data_dir)
    monkeypatch.setattr(config, "LOG_DIR", log_dir)
    monkeypatch.setattr(config, "REPORT_DIR", report_dir)

    config.ensure_app_directories()

    assert data_dir.is_dir()
    assert log_dir.is_dir()
    assert report_dir.is_dir()
    if os.name == "posix":
        for directory in (app_home, data_dir, log_dir, report_dir):
            assert directory.stat().st_mode & 0o077 == 0


def test_ensure_app_directories_rejects_symlinked_home(
    monkeypatch,
    tmp_path,
):
    app_home = tmp_path / "app"
    target = tmp_path / "target"
    target.mkdir()
    app_home.symlink_to(target, target_is_directory=True)
    monkeypatch.setattr(config, "APP_HOME", app_home)

    with pytest.raises(ConfigurationError, match="symbolic links"):
        config.ensure_app_directories()


def test_missing_client_id(
    monkeypatch,
):
    monkeypatch.delenv("CLIENT_ID", raising=False)

    monkeypatch.setenv("TENANT_ID", "tenant")

    with pytest.raises(ConfigurationError):
        load_graph_settings()


def test_get_database_url_uses_database_file_default(monkeypatch, tmp_path):
    database_file = tmp_path / "mail_analyzer.db"
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setattr(config, "DATABASE_FILE", database_file)

    assert get_database_url() == f"sqlite:///{database_file.as_posix()}"
    assert load_base_settings().database_url == get_database_url()


def test_get_database_file_resolves_custom_sqlite_url(monkeypatch, tmp_path):
    database_file = tmp_path / "custom" / "mail.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{database_file.as_posix()}")

    assert get_database_file() == database_file


def test_get_database_file_resolves_relative_sqlite_url(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("DATABASE_URL", "sqlite:///data/mail.db")

    assert get_database_file() == tmp_path / "data" / "mail.db"


@pytest.mark.parametrize(
    "database_url",
    [
        "sqlite:///:memory:",
        "sqlite:///file:shared?mode=memory&cache=shared&uri=true",
        "sqlite:///file::memory:?cache=shared&uri=true",
        "postgresql://user:password@localhost/mail_analyzer",
    ],
)
def test_get_database_file_returns_none_for_non_file_databases(database_url):
    assert get_database_file(database_url) is None
