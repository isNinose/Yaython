"""Exercise a callback offline with a synthetic message."""
import asyncio

from yaython import NewMessageEvent, Yaython


async def main() -> None:
    async with Yaython() as client:
        @client.hooks.on(NewMessageEvent)
        async def received(event: NewMessageEvent) -> None:
            print(event.raw.get("text"))

        await client.hooks.dispatch(NewMessageEvent(raw={"text": "Hello, Yaython!"}))


if __name__ == "__main__":
    asyncio.run(main())
