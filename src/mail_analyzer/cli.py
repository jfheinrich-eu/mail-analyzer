import typer

from mail_analyzer import __version__
from mail_analyzer.auth.graph_auth import (
    GraphAuthenticator,
)

app = typer.Typer(no_args_is_help=True)


@app.callback()
def main() -> None:
    pass


@app.command()
def health() -> None:

    print(f"Mail Analyzer {__version__}")

    print("Status: OK")


@app.command()
def login() -> None:

    auth = GraphAuthenticator()

    token = auth.acquire_token()

    if token:
        print("Authentication successful")


if __name__ == "__main__":
    app()
