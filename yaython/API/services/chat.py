"""Chat for the active account."""
from __future__ import annotations

from collections.abc import AsyncIterator

from yaython.models.chat_rooms_response import ChatRoomsResponse
from yaython.models.message_response import MessageResponse
from yaython.models.message_type import MessageType
from yaython.models.realm_message import RealmMessage

from ._base import Service, paginate


class ChatService(Service):
    async def rooms(self, *, before: int | None = None) -> ChatRoomsResponse:
        return await self.client.get_main_chat_rooms(from_timestamp=before)

    def history(self, room_id: int, *, limit: int = 20, page_size: int = 20,
                before: int | None = None) -> AsyncIterator[RealmMessage]:
        async def fetch(cursor: int | None, n: int) -> list[RealmMessage]:
            page = await self.client.get_chat_messages(
                id=room_id, number=n, from_message_id=cursor,
            )
            return page.messages or []

        return paginate(fetch, limit, page_size, before)

    async def send(self, room_id: int, text: str, *, reply_to: int | None = None) -> MessageResponse:
        if not text.strip():
            raise ValueError("empty message")
        return await self.client.send_chat_message(
            id=room_id, text=text, parent_id=reply_to, message_type=MessageType.TEXT,
        )
