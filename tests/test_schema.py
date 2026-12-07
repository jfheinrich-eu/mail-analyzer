"""Schema verification tests."""

from sqlalchemy import create_engine, inspect

# Required to register models.
import mail_analyzer.database.models  # noqa: F401
from mail_analyzer.database.base import Base


def test_schema_creation() -> None:
    """Verify schema creation."""

    engine = create_engine("sqlite:///:memory:")

    Base.metadata.create_all(
        bind=engine,
    )

    inspector = inspect(engine)

    assert {
        "accounts",
        "senders",
        "messages",
    } == set(inspector.get_table_names())


def test_accounts_columns() -> None:
    """Verify account schema."""

    engine = create_engine("sqlite:///:memory:")

    Base.metadata.create_all(
        bind=engine,
    )

    inspector = inspect(engine)

    columns = {column["name"] for column in inspector.get_columns("accounts")}

    assert {
        "id",
        "graph_id",
        "email",
        "display_name",
    }.issubset(columns)


def test_senders_columns() -> None:
    """Verify sender schema."""

    engine = create_engine("sqlite:///:memory:")

    Base.metadata.create_all(
        bind=engine,
    )

    inspector = inspect(engine)

    columns = {column["name"] for column in inspector.get_columns("senders")}

    assert {
        "id",
        "email",
        "display_name",
    }.issubset(columns)


def test_messages_columns() -> None:
    """Verify message schema."""

    engine = create_engine("sqlite:///:memory:")

    Base.metadata.create_all(
        bind=engine,
    )

    inspector = inspect(engine)

    columns = {column["name"] for column in inspector.get_columns("messages")}

    assert {
        "id",
        "graph_id",
        "account_id",
        "sender_id",
        "subject",
        "received_at",
        "is_read",
    }.issubset(columns)


def test_message_foreign_keys() -> None:
    """Verify message foreign-key constraints."""

    engine = create_engine("sqlite:///:memory:")

    Base.metadata.create_all(
        bind=engine,
    )

    inspector = inspect(engine)
    assert {
        "account_id",
        "sender_id",
    } == {fk["constrained_columns"][0] for fk in inspector.get_foreign_keys("messages")}


def test_message_foreign_key_columns() -> None:
    """Verify foreign-key column mappings."""

    engine = create_engine("sqlite:///:memory:")

    Base.metadata.create_all(
        bind=engine,
    )

    inspector = inspect(engine)

    foreign_keys = inspector.get_foreign_keys("messages")

    mappings = {
        (
            tuple(fk["constrained_columns"]),
            fk["referred_table"],
            tuple(fk["referred_columns"]),
        )
        for fk in foreign_keys
    }

    assert (
        ("account_id",),
        "accounts",
        ("id",),
    ) in mappings

    assert (
        ("sender_id",),
        "senders",
        ("id",),
    ) in mappings
