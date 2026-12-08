"""Application settings and data-directory configuration."""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy.engine import URL, make_url
from sqlalchemy.util import asbool

load_dotenv()


class ConfigurationError(RuntimeError):
    """Configuration is invalid or incomplete."""


#
# Directory structure
#

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
APP_HOME = Path(os.getenv("MAIL_ANALYZER_HOME") or PROJECT_ROOT).expanduser()
if not APP_HOME.is_absolute():
    APP_HOME = Path.cwd() / APP_HOME

DATA_DIR = APP_HOME / "data"
LOG_DIR = APP_HOME / "logs"
REPORT_DIR = APP_HOME / "reports"
DATABASE_FILE = DATA_DIR / "mail_analyzer.db"


def ensure_app_directories() -> None:
    """Create application directories with owner-only permissions.

    Raises:
        ConfigurationError: If an application directory is a symbolic link.
    """
    for directory in (
        APP_HOME,
        DATA_DIR,
        LOG_DIR,
        REPORT_DIR,
    ):
        if directory.is_symlink():
            raise ConfigurationError(
                "Application data directories must not be symbolic links."
            )

        directory.mkdir(
            parents=True,
            exist_ok=True,
            mode=0o700,
        )
        if os.name == "posix":
            directory.chmod(0o700)


#
# Graph configuration
#

GRAPH_SCOPES = [
    "User.Read",
    "Mail.Read",
]


#
# Settings models
#


@dataclass(frozen=True)
class BaseSettings:
    """Database and logging settings."""

    database_url: str
    log_level: str


@dataclass(frozen=True)
class GraphSettings:
    """Client ID, tenant, and authority for Microsoft Graph authentication."""

    client_id: str
    authority: str
    tenant_id: str = "common"


#
# Helpers
#


def _require(name: str) -> str:
    """Return a required environment variable or raise ConfigurationError."""
    value = os.getenv(name)

    if not value:
        raise ConfigurationError(f"Missing environment variable: {name}")

    return value


def get_log_level() -> int:
    """Return the logging level as an integer."""
    log_level = os.getenv("LOG_LEVEL", "INFO").upper()

    if log_level not in ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"):
        raise ConfigurationError(f"Invalid LOG_LEVEL value: {log_level}")

    return logging.getLevelNamesMapping()[log_level]


def get_database_url() -> str:
    """Return the database URL, using a default if unset."""
    return os.getenv(
        "DATABASE_URL",
        f"sqlite:///{DATABASE_FILE.as_posix()}",
    )


def get_database_file(database_url: str | URL | None = None) -> Path | None:
    """Return the SQLite file path or reject URI paths that cannot be guarded."""
    url = make_url(get_database_url() if database_url is None else database_url)
    if url.get_backend_name() != "sqlite" or url.database in (None, "", ":memory:"):
        return None

    if url.database.startswith("file:"):
        uri_flag = url.query.get("uri")
        if isinstance(uri_flag, str) and asbool(uri_flag):
            if url.database == "file::memory:" or url.query.get("mode") == "memory":
                return None

        raise ConfigurationError(
            "Database initialization does not support SQLite file URIs. "
            "Use a plain SQLite file path in DATABASE_URL."
        )

    database_path = Path(url.database)
    return database_path if database_path.is_absolute() else Path.cwd() / database_path


#
# Loaders
#


def load_base_settings() -> BaseSettings:
    """Load database and logging settings, using defaults when unset."""
    return BaseSettings(
        database_url=get_database_url(),
        log_level=os.getenv(
            "LOG_LEVEL",
            "INFO",
        ),
    )


def load_graph_settings() -> GraphSettings:
    """Load Microsoft Graph settings from environment variables.

    Raises:
        ConfigurationError: If CLIENT_ID is missing or empty.
    """
    tenant_id = os.getenv("TENANT_ID", "common")
    return GraphSettings(
        client_id=_require("CLIENT_ID"),
        authority=os.getenv(
            "AUTHORITY",
            f"https://login.microsoftonline.com/{tenant_id}",
        ),
        tenant_id=tenant_id,
    )
