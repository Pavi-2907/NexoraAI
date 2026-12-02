
import uuid6

from datetime import datetime, UTC
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.mysql import DATETIME
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base
from database.types import UUIDType

if TYPE_CHECKING:
    from models.user import User
    from models.message import Message


class Conversation(Base):
    __tablename__ = "conversations"

    id: Mapped[uuid6.UUID] = mapped_column(
        UUIDType(),
        primary_key=True,
        default=uuid6.uuid7,
    )

    user_id: Mapped[uuid6.UUID] = mapped_column(
        UUIDType(),
        ForeignKey("users.id"),
        nullable=False,
    )

    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DATETIME(fsp=6),
        nullable=False,
        default=lambda: datetime.now(UTC).replace(tzinfo=None),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DATETIME(fsp=6),
        nullable=False,
        default=lambda: datetime.now(UTC).replace(tzinfo=None),
        onupdate=lambda: datetime.now(UTC).replace(tzinfo=None),
    )

    user: Mapped["User"] = relationship(
        back_populates="conversations",
        lazy="raise",
    )

    messages: Mapped[list["Message"]] = relationship(
        back_populates="conversation",
        lazy="raise",
    )
