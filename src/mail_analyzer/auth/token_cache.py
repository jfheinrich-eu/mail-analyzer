"""Load and save the local MSAL token cache."""

from pathlib import Path

from msal import SerializableTokenCache

CACHE_FILE = Path(__file__).parent.parent.parent.parent / "data" / "token_cache.bin"


def load_cache() -> SerializableTokenCache:
    """Load the local token cache, returning an empty cache if it is absent."""
    cache = SerializableTokenCache()
    if CACHE_FILE.exists():
        with open(CACHE_FILE, "rb") as f:
            cache.deserialize(f.read().decode("utf-8"))
    return cache


def save_cache(cache: SerializableTokenCache) -> None:
    """Persist the local token cache when its state has changed."""
    if cache.has_state_changed:
        CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(CACHE_FILE, "wb") as f:
            f.write(cache.serialize().encode("utf-8"))
