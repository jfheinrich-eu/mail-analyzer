"""Tests for Microsoft Graph settings configuration."""

import pytest

from mail_analyzer.config import (
    ConfigurationError,
    load_graph_settings,
)


def test_missing_client_id(
    monkeypatch,
):
    """Ensure a missing client ID raises ConfigurationError."""
    monkeypatch.delenv(
        "CLIENT_ID",
        raising=False,
    )

    monkeypatch.setenv(
        "TENANT_ID",
        "tenant",
    )

    with pytest.raises(ConfigurationError):
        load_graph_settings()
