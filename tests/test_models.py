"""Tests for database models."""

from mail_analyzer.database.models import (
    Account,
    Message,
    Sender,
)


def test_account_tablename() -> None:
    """Verify account table name."""

    assert Account.__tablename__ == "accounts"


def test_sender_tablename() -> None:
    """Verify sender table name."""

    assert Sender.__tablename__ == "senders"


def test_message_tablename() -> None:
    """Verify message table name."""

    assert Message.__tablename__ == "messages"


def test_account_model() -> None:
    """Verify account model creation."""

    account = Account(
        graph_id="account-1",
        email="user@example.com",
        display_name="Example User",
    )

    assert account.email == "user@example.com"


def test_sender_model() -> None:
    """Verify sender model creation."""

    sender = Sender(
        email="sender@example.com",
        display_name="Example Sender",
    )

    assert sender.email == "sender@example.com"


def test_message_model() -> None:
    """Verify message model creation."""

    message = Message(
        graph_id="message-1",
        account_id=1,
        sender_id=1,
        subject="Test Subject",
        is_read=False,
    )

    assert message.subject == "Test Subject"
