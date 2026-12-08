"""Typer command-line interface for Mail Analyzer."""

import typer
from requests.exceptions import RequestException

from mail_analyzer import __version__
from mail_analyzer.auth.exceptions import AuthenticationError
from mail_analyzer.auth.graph_auth import (
    GraphAuthenticator,
)
from mail_analyzer.config import ConfigurationError
from mail_analyzer.database.init_db import (
    init_db,
)
from mail_analyzer.graph.exceptions import GraphError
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
    """Display information about the authenticated user."""
    try:
        profile = GraphClient().get("/me")
    except ConfigurationError:
        typer.echo(
            "Microsoft Graph configuration is incomplete. Check CLIENT_ID.",
            err=True,
        )
        raise typer.Exit(code=1) from None
    except AuthenticationError:
        typer.echo(
            "Microsoft sign-in failed. Try running mail-analyzer login again.",
            err=True,
        )
        raise typer.Exit(code=1) from None
    except (GraphError, RequestException):
        typer.echo("Could not retrieve the profile from Microsoft Graph.", err=True)
        raise typer.Exit(code=1) from None

    if not isinstance(profile, dict):
        typer.echo("Microsoft Graph returned an invalid user profile.", err=True)
        raise typer.Exit(code=1)

    typer.echo(f"Display Name: {profile.get('displayName') or 'Not available'}")
    typer.echo(f"Mail: {profile.get('mail') or 'Not available'}")
    typer.echo(f"UPN: {profile.get('userPrincipalName') or 'Not available'}")


if __name__ == "__main__":
    app()
