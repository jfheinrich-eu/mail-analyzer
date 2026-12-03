from __future__ import annotations

from msal import PublicClientApplication

from mail_analyzer.auth.exceptions import (
    AuthenticationError,
)
from mail_analyzer.auth.token_cache import (
    load_cache,
    save_cache,
)
from mail_analyzer.config import (
    GRAPH_SCOPES,
    load_graph_settings,
)


class GraphAuthenticator:
    """Handles Microsoft Graph authentication."""

    def __init__(self) -> None:

        self.settings = load_graph_settings()

        self.cache = load_cache()

        self.app = PublicClientApplication(
            client_id=self.settings.client_id,
            authority=self.settings.authority,
            token_cache=self.cache,
        )

    def acquire_token(self) -> str:
        """Returns an access token."""

        accounts = self.app.get_accounts()

        if accounts:

            result = self.app.acquire_token_silent(
                GRAPH_SCOPES,
                account=accounts[0],
            )

            if result and "access_token" in result:
                return result["access_token"]

        flow = self.app.initiate_device_flow(scopes=GRAPH_SCOPES)

        if "user_code" not in flow:
            raise AuthenticationError("Device flow initialization failed.")

        print(flow["message"])

        result = self.app.acquire_token_by_device_flow(flow)

        if "access_token" not in result:
            raise AuthenticationError(
                result.get(
                    "error_description",
                    "Authentication failed.",
                )
            )

        save_cache(self.cache)

        return result["access_token"]

    def get_account_name(self) -> str | None:
        """Returns display information about cached account."""

        accounts = self.app.get_accounts()

        if not accounts:
            return None

        return accounts[0].get("username")
