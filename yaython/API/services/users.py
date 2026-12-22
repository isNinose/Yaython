from yaython.models.hima_users_response import HimaUsersResponse
from yaython.models.user_response import UserResponse
from yaython.models.users_response import UsersResponse

from ._base import Service


class UserService(Service):
    async def profile(self, user_id: int) -> UserResponse:
        return await self.client.get_user(id=user_id)

    async def search(self, nickname: str) -> UsersResponse:
        if not nickname.strip():
            raise ValueError("nickname required")
        return await self.client.search_users(nickname=nickname)

    async def hima(self, *, number: int = 20) -> HimaUsersResponse:
        return await self.client.get_hima_users(number=number)
