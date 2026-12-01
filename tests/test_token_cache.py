from msal import SerializableTokenCache

from mail_analyzer.auth.token_cache import (
    save_cache,
)


def test_save_cache():

    cache = SerializableTokenCache()

    save_cache(cache)


def test_cache_createion():
    cache = SerializableTokenCache()

    assert hasattr(cache, "has_state_changed")
