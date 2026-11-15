"""``client.auth.keys.me()``: metadata about the calling key.

Hand-written because ``/auth/*`` carries the ``System`` tag, which
``scripts/generate_namespaces.py`` skips.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from ._client import Astroway, AsyncAstroway


class Keys:
    def __init__(self, client: Astroway) -> None:
        self._client = client

    def me(self) -> dict[str, Any]:
        """Plan, balance and status of the calling key, ``GET /v1/auth/keys/me``.

        Returns ``key_prefix``, ``plan``, ``credits_remaining``,
        ``credits_total_this_period``, ``period_end``, ``status``, ``domain``,
        ``domain_bound_at``, ``created_at``, ``referrer_source``. An unmetered key
        has null credits and ``unlimited: True``.
        """
        return self._client.get("/auth/keys/me")


class Auth:
    def __init__(self, client: Astroway) -> None:
        self.keys = Keys(client)


class AsyncKeys:
    def __init__(self, client: AsyncAstroway) -> None:
        self._client = client

    async def me(self) -> dict[str, Any]:
        """Async counterpart of :meth:`Keys.me`."""
        return await self._client.get("/auth/keys/me")


class AsyncAuth:
    def __init__(self, client: AsyncAstroway) -> None:
        self.keys = AsyncKeys(client)
