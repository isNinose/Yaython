"""Timeline, replies and media posts."""
from __future__ import annotations

from collections.abc import AsyncIterator, Sequence

from yaython.models.noreply_mode import NoreplyMode
from yaython.models.post import Post
from yaython.models.post_type import PostType
from yaython.models.posts_response import PostsResponse
from yaython.API.upload import MAX_IMAGES_PER_UPLOAD, Upload

from ._base import Service, paginate


class TimelineService(Service):
    async def feed(self, *, number: int = 20, before: int | None = None,
                   no_replies: bool = False) -> PostsResponse:
        return await self.client.get_timeline(
            noreply_mode=NoreplyMode.NOREPLY if no_replies else NoreplyMode.EMPTY,
            from_post_id=before, number=number,
        )

    def iter_posts(self, *, limit: int = 20, page_size: int = 20,
                   before: int | None = None, no_replies: bool = False) -> AsyncIterator[Post]:
        async def fetch(cursor: int | None, n: int) -> list[Post]:
            page = await self.feed(number=n, before=cursor, no_replies=no_replies)
            return page.posts or []

        return paginate(fetch, limit, page_size, before)

    async def post(self, text: str = "", *, reply_to: int | None = None,
                   group_id: int | None = None, images: Sequence[Upload] = ()) -> Post:
        files = list(images)
        if not files and not text.strip():
            raise ValueError("text or images required")
        if len(files) > MAX_IMAGES_PER_UPLOAD:
            raise ValueError(f"at most {MAX_IMAGES_PER_UPLOAD} images")
        attachments = {}
        if files:
            names = await self.client.upload_post_images(files=files)
            if not names or len(names) != len(files) or not all(names):
                raise ValueError("incomplete image upload")
            for i, name in enumerate(names, 1):
                key = "attachment_filename" if i == 1 else f"attachment_{i}_filename"
                attachments[key] = name
        return await self.client.create_post(
            x_jwt=self.client.generate_x_jwt(), text=text, group_id=group_id,
            in_reply_to=reply_to, post_type=PostType.IMAGE if files else PostType.TEXT,
            **attachments,
        )
