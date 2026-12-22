from yaython.models.conference_call_response import ConferenceCallResponse
from yaython.models.posts_response import PostsResponse

from ._base import Service


class CallService(Service):
    async def feed(self, *, group_id: int | None = None, number: int = 20) -> PostsResponse:
        return await self.client.get_call_timeline(group_id=group_id, number=number)

    async def details(self, call_id: int) -> ConferenceCallResponse:
        """Fetch call details without opening a media connection."""
        return await self.client.get_conference_call(call_id=call_id)

    @staticmethod
    def require_rtc_token(details: ConferenceCallResponse) -> str:
        """Reject a missing credential. Authorization is enforced by the RTC server."""
        call = details.conference_call
        if call is None:
            raise ValueError("missing conference call")
        token = (call.agora_token_2 or details.agora_token_2 or "").strip()
        if not token:
            raise ValueError("missing RTC token")
        return token
