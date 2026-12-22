from yaython.models.group_response import GroupResponse
from yaython.models.groups_response import GroupsResponse
from yaython.models.posts_response import PostsResponse

from ._base import Service


class GroupService(Service):
    async def get(self, group_id: int) -> GroupResponse:
        return await self.client.get_group(id=group_id)

    async def mine(self, *, before: int | None = None) -> GroupsResponse:
        return await self.client.list_my_groups(from_timestamp=before)

    async def search(self, keyword: str) -> GroupsResponse:
        return await self.client.list_groups(keyword=keyword)

    async def feed(self, group_id: int, *, number: int = 20,
                   before: int | None = None) -> PostsResponse:
        return await self.client.get_group_timeline(
            group_id=group_id, number=number, from_post_id=before,
        )
