
import uuid

from sqlalchemy.dialects.mysql import BINARY
from sqlalchemy.types import TypeDecorator


class UUIDType(TypeDecorator):
    """Store Python UUID objects as MySQL BINARY(16)."""

    impl = BINARY(16)
    cache_ok = True

    def process_bind_param(self, value, dialect):
        if value is None:
            return None

        if not isinstance(value, uuid.UUID):
            raise TypeError("UUIDType expects a Python UUID object.")

        return value.bytes

    def process_result_value(self, value, dialect):
        if value is None:
            return None

        return uuid.UUID(bytes=value)
