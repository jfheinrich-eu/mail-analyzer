"""SQLAlchemy models for senders and Outlook messages."""

from sqlalchemy import Boolean, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from mail_analyzer.database.base import Base


class Account(Base):
    """Mail account."""

    __tablename__ = "accounts"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    graph_id: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
        String(320),
        nullable=False,
    )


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

    sender_id: Mapped[int | None] = mapped_column(
        ForeignKey("senders.id"),
    )

    subject: Mapped[str] = mapped_column(
        String(1024),
        nullable=False,
    )

    is_read: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )
