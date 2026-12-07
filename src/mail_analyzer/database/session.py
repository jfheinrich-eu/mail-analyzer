"""Configure the database engine and session factory."""

from __future__ import annotations

from sqlite3 import Connection

from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import ConnectionPoolEntry

from mail_analyzer.config import (
    load_base_settings,
)


def _enable_sqlite_foreign_keys(
    dbapi_connection: Connection,
    _connection_record: ConnectionPoolEntry,
) -> None:
    """Enable foreign keys before the SQLite connection starts a transaction."""
    previous_mode = dbapi_connection.autocommit
    dbapi_connection.autocommit = True
    try:
        dbapi_connection.execute("PRAGMA foreign_keys=ON").close()
    finally:
        dbapi_connection.autocommit = previous_mode


def create_database_engine(database_url: str) -> Engine:
    """Create an application engine with SQLite foreign-key enforcement."""
    database_engine = create_engine(database_url, echo=False)
    if database_engine.dialect.name == "sqlite":
        event.listen(database_engine, "connect", _enable_sqlite_foreign_keys)
    return database_engine


settings = load_base_settings()
engine = create_database_engine(settings.database_url)
SessionLocal = sessionmaker(
    bind=engine,
)
