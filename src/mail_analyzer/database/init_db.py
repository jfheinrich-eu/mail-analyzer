"""Initialize the application's database schema."""

from mail_analyzer.config import (
    ensure_app_directories,
)
from mail_analyzer.database.base import (
    Base,
)
from mail_analyzer.database.session import (
    engine,
)


def init_db() -> None:
    """Create required directories and missing database tables."""
    ensure_app_directories()
    Base.metadata.create_all(bind=engine)
