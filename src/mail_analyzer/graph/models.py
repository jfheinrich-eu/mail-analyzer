"""Graph API response models."""

from dataclasses import dataclass


@dataclass(frozen=True)
class GraphUser:
    """Represents the current Graph user."""

    display_name: str | None
    mail: str | None
    user_principal_name: str | None
