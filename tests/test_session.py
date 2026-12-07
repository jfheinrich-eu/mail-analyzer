"""Session management tests."""

from collections.abc import Iterator
from sqlite3 import Connection, connect

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from mail_analyzer.database.base import Base
from mail_analyzer.database.models import Account, Message, Sender
from mail_analyzer.database.session import (
    SessionLocal,
    create_database_engine,
    engine,
)


@pytest.fixture
def sqlite_engine() -> Iterator[Engine]:
    """Create an independent SQLite database for each test."""
    test_engine = create_database_engine("sqlite:///:memory:")
    try:
        Base.metadata.create_all(bind=test_engine)
        yield test_engine
    finally:
        test_engine.dispose()


@pytest.fixture
def db_session(sqlite_engine: Engine) -> Iterator[Session]:
    """Open and close a session from the application session factory."""
    with SessionLocal(bind=sqlite_engine) as session:
        yield session


def test_database_engine(sqlite_engine: Engine) -> None:
    """Verify SQLite connectivity."""
    with sqlite_engine.connect() as connection:
        assert connection.scalar(text("SELECT 1")) == 1


def test_session_factory_uses_application_engine() -> None:
    """Verify the factory creates a session bound to the configured engine."""
    with SessionLocal() as session:
        assert session.get_bind() is engine


def test_sqlite_foreign_keys_are_enabled(sqlite_engine: Engine) -> None:
    """Verify SQLite enables foreign-key enforcement on connect."""
    with sqlite_engine.connect() as connection:
        assert connection.scalar(text("PRAGMA foreign_keys")) == 1


def test_independent_sqlite_engine_keeps_its_foreign_key_setting() -> None:
    """Verify that the application leaves other engines' settings alone."""

    def connect_without_foreign_keys() -> Connection:
        connection = connect(":memory:")
        connection.execute("PRAGMA foreign_keys=OFF").close()
        return connection

    independent_engine = create_engine(
        "sqlite://", creator=connect_without_foreign_keys
    )
    try:
        with independent_engine.connect() as connection:
            assert connection.scalar(text("PRAGMA foreign_keys")) == 0
    finally:
        independent_engine.dispose()


@pytest.mark.parametrize(("account_id", "sender_id"), [(999, 1), (1, 999)])
def test_rejects_invalid_foreign_keys(
    db_session: Session,
    account_id: int,
    sender_id: int,
) -> None:
    """Reject each invalid foreign key while the other reference is valid."""
    db_session.add_all(
        [
            Account(id=1, graph_id="account-1", email="owner@example.test"),
            Sender(id=1, email="sender@example.test"),
        ]
    )
    db_session.flush()

    db_session.add(
        Message(
            graph_id="message-1",
            account_id=account_id,
            sender_id=sender_id,
            subject="Test",
        )
    )

    with pytest.raises(IntegrityError, match="FOREIGN KEY constraint failed"):
        db_session.flush()
    db_session.rollback()


@pytest.mark.parametrize("with_sender", [True, False])
def test_accepts_valid_foreign_keys(db_session: Session, with_sender: bool) -> None:
    """Persist a valid account with either a valid sender or no sender."""
    account = Account(graph_id="account-1", email="owner@example.test")
    sender = Sender(email="sender@example.test") if with_sender else None
    message = Message(
        graph_id="message-1",
        account=account,
        sender=sender,
        subject="Test",
    )
    db_session.add(message)
    db_session.commit()

    assert message.account_id == account.id
    assert message.sender_id == (sender.id if sender is not None else None)
