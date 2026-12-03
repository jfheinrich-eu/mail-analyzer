"""Graph API client."""

from __future__ import annotations

import logging
import time

import requests

from mail_analyzer.auth.graph_auth import (
    GraphAuthenticator,
)
from mail_analyzer.graph.exceptions import (
    GraphError,
    GraphRateLimitError,
)

LOGGER = logging.getLogger(__name__)

GRAPH_BASE_URL = "https://graph.microsoft.com/v1.0"

REQUEST_TIMEOUT = 30

MAX_RETRIES = 3


class GraphClient:
    """Simple Microsoft Graph API client."""

    def __init__(self) -> None:
        auth = GraphAuthenticator()

        access_token = auth.acquire_token()

        self._session = requests.Session()

        self._session.headers.update(
            {
                "Authorization": f"Bearer {access_token}",
                "Accept": "application/json",
                "User-Agent": "mail-analyzer/0.1.0",
            }
        )

    def get(
        self,
        endpoint: str,
    ) -> dict:
        """
        Execute a GET request against Graph.

        Args:
            endpoint:
                Graph endpoint beginning
                with '/'.

        Returns:
            Parsed JSON response.
        """

        url = GRAPH_BASE_URL + endpoint

        for attempt in range(MAX_RETRIES):

            response = self._session.get(
                url,
                timeout=REQUEST_TIMEOUT,
            )

            if response.status_code == 429:

                retry_after = int(
                    response.headers.get(
                        "Retry-After",
                        "5",
                    )
                )

                LOGGER.warning(
                    "Graph rate limited. " "Retrying in %s seconds.",
                    retry_after,
                )

                time.sleep(retry_after)

                continue

            if response.ok:
                return response.json()

            if 500 <= response.status_code < 600:
                time.sleep(2**attempt)
                continue

            raise GraphError(f"Graph request failed " f"({response.status_code})")

        raise GraphRateLimitError(f"Unable to retrieve " f"{endpoint}")
