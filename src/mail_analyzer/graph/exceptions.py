"""Exceptions used by the Graph API layer."""


class GraphError(RuntimeError):
    """Base exception for Graph API failures."""


class GraphAuthenticationError(GraphError):
    """Authentication against Microsoft Graph failed."""


class GraphRateLimitError(GraphError):
    """Microsoft Graph rate limit exceeded."""
