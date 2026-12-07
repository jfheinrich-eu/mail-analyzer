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

settings = load_base_settings()

engine = create_engine(
    settings.database_url,
    echo=False,
)


@event.listens_for(
    Engine,
    "connect",
)
def enable_foreign_keys(
    dbapi_connection: Connection,
    connection_record: ConnectionPoolEntry,
) -> None:
    """Enable foreign key support for SQLite."""

    cursor = dbapi_connection.cursor()

    cursor.execute("PRAGMA foreign_keys=ON")

    cursor.close()


SessionLocal = sessionmaker(
    bind=engine,
)
