"""Tests for SQLAlchemy database models."""

from mail_analyzer.database.models import (
    Message,
)


def test_message_model():
    """Verify a message's subject can be read from its model instance."""
    message = Message(
        graph_id="abc",
        subject="hello",
        is_read=False,
    )

    assert message.subject == "hello"
