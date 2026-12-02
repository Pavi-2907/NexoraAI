
import os
from sqlalchemy import URL
from sqlalchemy.ext.asyncio import create_async_engine

from database.connection import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
)

# Read migration account credentials from environment variables.
MIGRATION_DB_USER = os.getenv("MIGRATION_DB_USER")
MIGRATION_DB_PASSWORD = os.getenv("MIGRATION_DB_PASSWORD")


# Validate migration account credentials.
if not MIGRATION_DB_USER or not MIGRATION_DB_PASSWORD:
    raise RuntimeError(
        "Missing migration database credentials. "
        "Check MIGRATION_DB_USER and MIGRATION_DB_PASSWORD in .env."
    )


# Construct the migration database URL safely.
migration_database_url = URL.create(
    drivername="mysql+asyncmy",
    username=MIGRATION_DB_USER,
    password=MIGRATION_DB_PASSWORD,
    host=DB_HOST,
    port=int(DB_PORT),
    database=DB_NAME,
)


# Create a separate asynchronous engine for Alembic.
migration_engine = create_async_engine(
    migration_database_url,
    echo=False,
    pool_pre_ping=True,
)
