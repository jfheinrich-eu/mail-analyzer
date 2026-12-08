"""Initialize the application's database schema."""

import mail_analyzer.database.models  # noqa: F401
from mail_analyzer.config import (
    ConfigurationError,
    ensure_app_directories,
    get_database_file,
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
            Allow reinitialization of an existing SQLite database file.
    """

    database_file = get_database_file(engine.url)

    if database_file is None and force:
        raise ConfigurationError(
            "Force reinitialization is only supported for file-backed SQLite databases."
        )

    ensure_app_directories()

    if database_file is not None and database_file.exists():
        if not force:
            raise DatabaseAlreadyExistsError(
                f"Database {database_file} already exists. Use --force to reinitialize."
            )

        print()
        print("WARNING!")
        print()
        print(f"The database {database_file} already exists.")
        print("Reinitializing will delete all existing data.")
        print()
        print("Type 'overwrite' to continue, or anything else to cancel.")

        confirmation = (input("> ")).strip()

        if confirmation != "overwrite":

            print("Operation cancelled.")

            return False

        # SQLite may keep the old file open through pooled connections.
        engine.dispose()
        database_file.unlink()

    Base.metadata.create_all(bind=engine)
    return True
