"""Microsoft identity platform authentication for Graph access."""

from __future__ import annotations

from msal import (
    PublicClientApplication,
)

from mail_analyzer.auth.exceptions import (
    AuthenticationError,
)
from mail_analyzer.auth.token_cache import (
    load_cache,
    save_cache,
)
from mail_analyzer.config import (
    GRAPH_SCOPES,
    load_settings,
)


class GraphAuthenticator:
    """Authenticate with Microsoft Graph using an MSAL public client."""

    def __init__(self) -> None:
        """Initialize MSAL with application settings and the local token cache."""
        self.settings = load_settings()
        self.cache = load_cache()
        self.app = PublicClientApplication(
            client_id=self.settings.client_id,
            authority=(
                "https://login.microsoftonline.com/" f"{self.settings.tenant_id}"
            ),
            token_cache=self.cache,
        )

    def acquire_token(
        self,
    ) -> str:
        """Return an access token using silent or device authentication.

        Raises:
            AuthenticationError: If device authentication fails or returns no token.
        """
        accounts = self.app.get_accounts()
        if accounts:
            result = self.app.acquire_token_silent(
                GRAPH_SCOPES,
                account=accounts[0],
            )

            if result and ("access_token" in result):
                return result["access_token"]

        flow = self.app.initiate_device_flow(scopes=GRAPH_SCOPES)
        if "user_code" not in flow:
            raise AuthenticationError("Device flow failed.")

        print(flow["message"])
        result = self.app.acquire_token_by_device_flow(flow)
        if "access_token" not in result:
            raise AuthenticationError(
                result.get("error_description", "Authentication failed.")
            )

        save_cache(self.cache)
        return result["access_token"]
