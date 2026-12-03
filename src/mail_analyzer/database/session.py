"""Configure the database engine and session factory."""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from mail_analyzer.config import (
    load_base_settings,
)

settings = load_base_settings()

engine = create_engine(
    settings.database_url,
    echo=False,
)

SessionLocal = sessionmaker(
    bind=engine,
)
