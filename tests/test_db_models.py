"""Tests for SQLAlchemy database models."""

from mail_analyzer.database.models import (
    Account,
    Message,
    Sender,
)


def test_message_model():
    """Verify a message's subject can be read from its model instance."""
    message = Message(
        graph_id="abc",
        subject="hello",
        is_read=False,
    )

    assert message.subject == "hello"


def test_account_model():
    """Verify an account's email can be read from its model instance."""
    account = Account(graph_id="abc", email="test@example.com")

    assert account.email == "test@example.com"


def test_sender_model():
    """Verify a sender's email can be read from its model instance."""
    sender = Sender(email="test@example.com", display_name="Test User")

    assert sender.email == "test@example.com"
    assert sender.display_name == "Test User"
