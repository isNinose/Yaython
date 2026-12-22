"""Read up to 20 posts using an interactive login. Nothing is posted or saved."""
import asyncio
from getpass import getpass

from yaython import MemorySessionStore, Yaython


async def main() -> None:
    email = input("Email: ").strip()
    password = getpass("Password: ")
    code = getpass("2FA (optional): ") or None
    async with Yaython(session_store=MemorySessionStore()) as client:
        await client.login_with_email(email=email, password=password, two_fa_code=code)
        async for post in client.timeline.iter_posts(limit=20):
            print(post.id, post.text)


if __name__ == "__main__":
    asyncio.run(main())
