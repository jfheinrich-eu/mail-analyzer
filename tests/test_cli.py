from unittest.mock import Mock

import pytest
from requests.exceptions import Timeout
from typer.testing import (
    CliRunner,
)

from mail_analyzer import cli
from mail_analyzer.auth.exceptions import AuthenticationError
from mail_analyzer.cli import app
from mail_analyzer.config import ConfigurationError
from mail_analyzer.graph.exceptions import GraphError

runner = CliRunner()


def test_health():
    result = runner.invoke(
        app,
        ["health"],
    )

    assert result.exit_code == 0

    assert "Status: OK" in result.stdout


@pytest.mark.parametrize(
    ("mail", "expected_mail"),
    [
        ("mail@example.test", "mail@example.test"),
        (None, "Not available"),
    ],
)
def test_whoami_displays_profile(monkeypatch, mail, expected_mail):
    client = Mock()
    client.get.return_value = {
        "displayName": "Test User",
        "mail": mail,
        "userPrincipalName": "upn@example.test",
    }
    monkeypatch.setattr(cli, "GraphClient", Mock(return_value=client))

    result = runner.invoke(app, ["whoami"])

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout.splitlines() == [
        "Display Name: Test User",
        f"Mail: {expected_mail}",
        "UPN: upn@example.test",
    ]
    client.get.assert_called_once_with("/me")


@pytest.mark.parametrize(
    ("error_type", "message"),
    [
        (ConfigurationError, "Check CLIENT_ID"),
        (AuthenticationError, "Microsoft sign-in failed."),
    ],
)
def test_whoami_handles_client_initialization_error(monkeypatch, error_type, message):
    monkeypatch.setattr(
        cli, "GraphClient", Mock(side_effect=error_type("internal details"))
    )

    result = runner.invoke(app, ["whoami"])

    assert result.exit_code == 1
    assert result.stdout == ""
    assert message in result.stderr
    assert "internal details" not in result.stderr


@pytest.mark.parametrize("error_type", [GraphError, Timeout])
def test_whoami_handles_graph_request_error(monkeypatch, error_type):
    client = Mock()
    client.get.side_effect = error_type("internal details")
    monkeypatch.setattr(cli, "GraphClient", Mock(return_value=client))

    result = runner.invoke(app, ["whoami"])

    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == "Could not retrieve the profile from Microsoft Graph.\n"


def test_whoami_rejects_non_object_response(monkeypatch):
    client = Mock()
    client.get.return_value = []
    monkeypatch.setattr(cli, "GraphClient", Mock(return_value=client))

    result = runner.invoke(app, ["whoami"])

    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == "Microsoft Graph returned an invalid user profile.\n"
