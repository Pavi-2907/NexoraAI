
import asyncio
from logging.config import fileConfig

from alembic import context
from sqlalchemy.engine import Connection

from database.migration_connection import migration_engine
from database.base import Base

# Import all models so their tables are registered in Base.metadata.
from models.user import User
from models.conversation import Conversation
from models.message import Message


# Access Alembic configuration.
config = context.config

# Configure logging using alembic.ini.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Provide SQLAlchemy metadata for migration autogeneration.
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Generate migration SQL without opening a database connection."""

    context.configure(
        url=migration_engine.url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    """Run migrations using a synchronous SQLAlchemy connection."""

    context.configure(
        connection=connection,
        target_metadata=target_metadata,
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """Connect through the existing asynchronous database engine."""

    try:
        async with migration_engine.connect() as connection:
            await connection.run_sync(do_run_migrations)
    finally:
        await migration_engine.dispose()


def run_migrations_online() -> None:
    """Run migrations with an active database connection."""

    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
