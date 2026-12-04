"""Typer command-line interface for Mail Analyzer."""

import typer

from mail_analyzer import __version__
from mail_analyzer.auth.graph_auth import (
    GraphAuthenticator,
)
from mail_analyzer.database.init_db import (
    init_db,
)
from mail_analyzer.graph.graph_client import (
    GraphClient,
)

app = typer.Typer(no_args_is_help=True)


@app.callback()
def main() -> None:
    """Handle top-level CLI invocation."""


@app.command()
def health() -> None:
    """Display the application version and basic health status."""
    print(f"Mail Analyzer {__version__}")
    print("Status: OK")


@app.command()
def login() -> None:
    """Run the interactive sign-in flow."""
    auth = GraphAuthenticator()
    token = auth.acquire_token()
    if token:
        print("Authentication successful.")
    else:
        print("Authentication failed.")


@app.command(name="db-init")
def db_init(
    force: bool = typer.Option(
        False,
        help=("Allow initialization " "of existing database."),
    ),
) -> None:
    """Initialize the database schema."""
    if init_db(force=force):
        print("Database initialized")


@app.command()
def whoami() -> None:
    """
    Display information about
    the authenticated user.
    """

    client = GraphClient()

    me = client.get("/me")

    print(f"Display Name: " f"{me.get('displayName')}")

    print(f"Mail: " f"{me.get('mail')}")

    print(f"UPN: " f"{me.get('userPrincipalName')}")


if __name__ == "__main__":
    app()
