"""Shared client and bounded, duplicate-free cursor pagination."""
from __future__ import annotations

from collections.abc import AsyncIterator, Awaitable, Callable, Sequence
from typing import TYPE_CHECKING, Protocol, TypeVar

if TYPE_CHECKING:
    from yaython.client import Client


class Service:
    def __init__(self, client: Client) -> None:
        self.client = client


class _Item(Protocol):
    @property
    def id(self) -> int | None: ...


T = TypeVar("T", bound=_Item)


async def paginate(
    fetch: Callable[[int | None, int], Awaitable[Sequence[T]]],
    limit: int,
    page_size: int,
    before: int | None,
) -> AsyncIterator[T]:
    """Allow overlapping pages. Stop on empty pages or a stalled cursor."""
    if limit < 0 or page_size <= 0:
        raise ValueError("limit must be >= 0 and page_size must be positive")
    seen: set[int] = set()
    cursor = before
    while len(seen) < limit:
        items = await fetch(cursor, min(page_size, limit - len(seen)))
        oldest = cursor
        for item in items:
            key = item.id
            if key is None or key in seen or (cursor is not None and key >= cursor):
                continue
            seen.add(key)
            oldest = key if oldest is None else min(oldest, key)
            yield item
            if len(seen) >= limit:
                return
        if oldest == cursor:
            return
        cursor = oldest
