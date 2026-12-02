"""Typer command-line interface for Mail Analyzer."""

import typer

from mail_analyzer import __version__
from mail_analyzer.auth.graph_auth import (
    GraphAuthenticator,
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
        print("Authentication successful")


if __name__ == "__main__":
    app()
