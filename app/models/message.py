
import uuid6

from datetime import datetime, UTC
from enum import Enum as PyEnum
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey, Index, Text
from sqlalchemy.dialects.mysql import DATETIME
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base
from database.types import UUIDType

if TYPE_CHECKING:
    from models.conversation import Conversation


class MessageRole(PyEnum):
    USER = "user"
    ASSISTANT = "assistant"


class Message(Base):
    __tablename__ = "messages"

    __table_args__ = (
        Index(
            "ix_messages_conversation_created_id",
            "conversation_id",
            "created_at",
            "id",
        ),
    )

    id: Mapped[uuid6.UUID] = mapped_column(
        UUIDType(),
        primary_key=True,
        default=uuid6.uuid7,
    )

    conversation_id: Mapped[uuid6.UUID] = mapped_column(
        UUIDType(),
        ForeignKey("conversations.id"),
        nullable=False,
    )

    role: Mapped[MessageRole] = mapped_column(
        Enum(
            MessageRole,
            name="message_role",
            values_callable=lambda enum_cls: [
                member.value for member in enum_cls
            ],
        ),
        nullable=False,
    )

    content: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DATETIME(fsp=6),
        nullable=False,
        default=lambda: datetime.now(UTC).replace(tzinfo=None),
    )

    conversation: Mapped["Conversation"] = relationship(
        back_populates="messages",
        lazy="raise",
    )
