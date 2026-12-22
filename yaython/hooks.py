"""Typed async event callbacks. One dispatcher per client, no global state."""
from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import TYPE_CHECKING, Any, TypeVar

from .event_stream import Channel, Event, EventStreamOptions

if TYPE_CHECKING:
    from .client import Client

E = TypeVar("E", bound=Event)
Handler = Callable[[E], Awaitable[None]]


class Hooks:
    def __init__(self, client: Client) -> None:
        self._client = client
        self._handlers: list[tuple[type[Event], Handler[Any]]] = []

    def on(self, event_type: type[E]) -> Callable[[Handler[E]], Handler[E]]:
        """Register an async callback. A base Event callback receives every event."""
        if not issubclass(event_type, Event):
            raise TypeError("expected an Event subclass")

        def register(callback: Handler[E]) -> Handler[E]:
            if (event_type, callback) not in self._handlers:
                self._handlers.append((event_type, callback))
            return callback
        return register

    def remove(self, callback: Handler[Any]) -> None:
        self._handlers = [(kind, fn) for kind, fn in self._handlers if fn != callback]

    async def dispatch(self, event: Event) -> None:
        for kind, callback in tuple(self._handlers):
            if isinstance(event, kind):
                await callback(event)

    async def listen(self, channel: Channel, *, options: EventStreamOptions | None = None) -> None:
        """Process in registration order. Errors and cancellation close the stream."""
        async with self._client.open_event_stream(options) as stream:
            subscription = await stream.subscribe(channel)
            async for event in subscription:
                await self.dispatch(event)
