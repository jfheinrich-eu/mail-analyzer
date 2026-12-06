"""SQLAlchemy models for senders and Outlook messages."""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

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

    display_name: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    messages: Mapped[list["Message"]] = relationship(
        back_populates="account",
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

    messages: Mapped[list["Message"]] = relationship(
        back_populates="sender",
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

    account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False,
    )

    sender_id: Mapped[int | None] = mapped_column(
        ForeignKey("senders.id"),
        nullable=True,
    )

    subject: Mapped[str] = mapped_column(
        String(1024),
        nullable=False,
    )

    received_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    is_read: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    account: Mapped[Account] = relationship(
        back_populates="messages",
    )

    sender: Mapped[Sender | None] = relationship(
        back_populates="messages",
    )
