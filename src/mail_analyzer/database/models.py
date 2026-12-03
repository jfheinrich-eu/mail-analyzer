"""SQLAlchemy models for senders and Outlook messages."""

from sqlalchemy import Boolean, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from mail_analyzer.database.base import Base


class Sender(Base):
    """Map sender email addresses and optional display names."""

    __tablename__ = "senders"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    email: Mapped[str] = mapped_column(
        String(320),
        unique=True,
        nullable=False,
    )

    display_name: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )


class Message(Base):
    """Map Microsoft Graph message IDs, subjects, and read states."""

    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    graph_id: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
    )

    subject: Mapped[str] = mapped_column(
        String(1024),
        nullable=False,
    )

    is_read: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )
