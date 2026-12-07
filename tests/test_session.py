"""Session management tests."""

import pytest
from sqlalchemy import text
from sqlalchemy.exc import (
    IntegrityError,
)
from sqlalchemy.orm import (
    Session,
)

from mail_analyzer.database.base import (
    Base,
)
from mail_analyzer.database.models import (
    Message,
)
from mail_analyzer.database.session import (
    engine,
)


def test_database_engine() -> None:
    """Verify engine creation."""

    with engine.connect() as conn:

        result = conn.execute(text("SELECT 1"))

        assert result.scalar() == 1


def test_account_fk_enforcement() -> None:
    """Verify account FK enforcement."""

    Base.metadata.create_all(bind=engine)

    session = Session(bind=engine)

    message = Message(
        graph_id="msg-1",
        account_id=999,
        sender_id=None,
        subject="Test",
        is_read=False,
    )

    session.add(message)

    with pytest.raises(IntegrityError):
        session.commit()
