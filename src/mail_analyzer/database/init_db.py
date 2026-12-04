"""Initialize the application's database schema."""

import mail_analyzer.database.models  # noqa: F401
from mail_analyzer.config import (
    DATABASE_FILE,
    ensure_app_directories,
)
from mail_analyzer.database.base import (
    Base,
)
from mail_analyzer.database.exceptions import (
    DatabaseAlreadyExistsError,
)
from mail_analyzer.database.session import (
    engine,
)


def init_db(*, force: bool = False) -> bool:
    """
    Create required directories and missing database tables.
    Args:
        force:
            Allow initialization
            when database already exists.
    """

    ensure_app_directories()

    if DATABASE_FILE.exists():
        if not force:
            raise DatabaseAlreadyExistsError(
                f"Database {DATABASE_FILE} already exists. Use --force to reinitialize."
            )

        print()
        print("WARNING!")
        print()
        print(f"The database {DATABASE_FILE} already exists.")
        print("Reinitializing will delete all existing data.")
        print()
        print("Type 'overwrite' to continue, or anything else to cancel.")

        confirmation = (input("> ")).strip()

        if confirmation != "overwrite":

            print("Operation cancelled.")

            return False

        DATABASE_FILE.unlink()

    Base.metadata.create_all(bind=engine)
    return True
