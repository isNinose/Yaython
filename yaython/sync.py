"""Synchronous interface over the existing asynchronous client."""
from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator, Iterator
from functools import wraps
from inspect import isawaitable
from threading import get_ident
from typing import Any, TypeVar

from .client import Client
from .models.noreply_mode import NoreplyMode
from .models.posts_response import PostsResponse
from .session import MemorySessionStore
from .tokens import Tokens

T = TypeVar("T")


def _ensure_sync() -> None:
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return
    raise RuntimeError("An event loop is running. Use async with yaython.Client() instead.")


class _SyncMethods:
    """Adapt service methods and SDK operations without duplicating their implementations."""

    def __init__(self, owner: Yay, target: Any):
        self._owner = owner
        self._target = target

    def __getattr__(self, name: str):
        if name.startswith("_") or name == "open_event_stream":
            raise AttributeError(name)
        method = getattr(self._target, name)
        if not callable(method):
            raise AttributeError(name)

        @wraps(method)
        def call(*args, **kwargs):
            self._owner._check()
            value = method(*args, **kwargs)
            if isawaitable(value):
                return self._owner._loop.run_until_complete(value)
            if isinstance(value, AsyncIterator):
                return self._owner._iterate(value)
            return value

        return call

    def __dir__(self):
        methods = {name for name in dir(type(self._target))
                   if not name.startswith("_") and name != "open_event_stream"
                   and callable(getattr(type(self._target), name))}
        return sorted(set(super().__dir__()) | methods)


class Yay(_SyncMethods):
    """Synchronous client. A supplied token pair takes precedence over the password.

    With tokens, email is a local label only. The server determines the account.
    Use as a context manager or call close() when finished.
    """

    def __init__(self, email: str, password: str | None = None,
                 access_token: str | None = None, refresh_token: str | None = None,
                 *, two_fa_code: str | None = None, token_source: str = "web"):
        _ensure_sync()
        if not isinstance(email, str) or not email.strip():
            raise ValueError("email is required")
        email = email.strip()
        use_tokens = access_token is not None or refresh_token is not None
        if use_tokens:
            for value in (access_token, refresh_token):
                if (not isinstance(value, str) or not value or not value.isascii()
                        or not value.isprintable() or " " in value):
                    raise ValueError("Supply both access_token and refresh_token without whitespace")
            if token_source not in ("web", "app"):
                raise ValueError("token_source must be 'web' or 'app'")
            if two_fa_code:
                raise ValueError("two_fa_code is only used with password login")
        elif not password:
            raise ValueError("Supply a password or both tokens")
        self._thread = get_ident()
        client = Client(session_store=MemorySessionStore())
        super().__init__(self, client)
        self._loop = asyncio.new_event_loop()
        try:
            if use_tokens:
                assert access_token is not None and refresh_token is not None
                client.set_oauth_key(client.web_api_key if token_source == "web" else client.api_key)
                client.set_tokens(access_token, refresh_token)
                # Read-only check through the normal SDK transport, including 401 refresh.
                status = self._loop.run_until_complete(client.get_chat_request_count())
                if status is None or status.total is None:
                    raise ValueError("Could not confirm the token session")
                # Token pairs carry no verified account ID. Do not infer it from the email.
                client.set_login_identity(email, 0)
            else:
                self._loop.run_until_complete(client.login_with_email(
                    email=email, password=password, two_fa_code=two_fa_code,
                ))
            self.timeline = _SyncMethods(self, client.timeline)
            self.chat = _SyncMethods(self, client.chat)
            self.groups = _SyncMethods(self, client.groups)
            self.users = _SyncMethods(self, client.users)
            self.calls = _SyncMethods(self, client.calls)
        except BaseException:
            self.close()
            raise

    def _check(self) -> None:
        if self._loop.is_closed():
            raise RuntimeError("Yay client is closed")
        if get_ident() != self._thread:
            raise RuntimeError("Use the Yay client on the thread that created it")
        _ensure_sync()

    def _iterate(self, source: AsyncIterator[T]) -> Iterator[T]:
        try:
            while True:
                self._check()
                try:
                    item = self._loop.run_until_complete(anext(source))
                except StopAsyncIteration:
                    return
                yield item
        finally:
            if not self._loop.is_closed() and hasattr(source, "aclose"):
                self._loop.run_until_complete(source.aclose())

    @property
    def tokens(self) -> Tokens:
        """Current in-memory credentials, including any refresh rotation."""
        self._check()
        return self._target.tokens

    @property
    def user_id(self) -> int:
        return self._target.user_id

    @property
    def current_email(self) -> str:
        return self._target.current_email

    def get_timeline(self, number: int = 20, *, noreply_mode: NoreplyMode = NoreplyMode.EMPTY,
                     **options: Any) -> PostsResponse:
        self._check()
        return self._loop.run_until_complete(self._target.get_timeline(
            number=number, noreply_mode=noreply_mode, **options,
        ))

    def close(self) -> None:
        if self._loop.is_closed():
            return
        self._check()
        try:
            self._loop.run_until_complete(self._target.close())
            self._loop.run_until_complete(self._loop.shutdown_asyncgens())
            self._loop.run_until_complete(self._loop.shutdown_default_executor())
        finally:
            self._loop.close()

    def __enter__(self) -> Yay:
        self._check()
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()
