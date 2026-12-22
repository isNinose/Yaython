"""Offline regression tests for the Yaython additions."""
import asyncio
import inspect
import json
from unittest.mock import AsyncMock
from urllib.parse import parse_qs, urlsplit

import pytest

import yaython as y
from yaython import reports
from ._server import serve
from ._ws_server import serve_ws


def test_report_matches_callable_api():
    report = reports.summary()
    assert report["csv"] == {"first": 179, "second": 194, "common": 174, "unique": 199}
    assert sum(report["definitions"].values()) == 544
    assert sum(report["android_classes"].values()) == 431
    assert report["severity"] == {"高": 3, "中": 9, "低": 5, "情報": 3}
    assert len(reports.search()) == 247
    assert len({op.path for op in reports.search()}) == 222
    assert len(reports.search(source="android")) == 247
    assert reports.search("GET_TIMELINE", service="posts", method="get")[0].name == "get_timeline"
    assert not reports.search("missing operation")
    for op in reports.search():
        assert callable(getattr(y.Client, op.name))


async def test_services_bind_to_generated_apis():
    async with y.Yaython(session_store=y.MemorySessionStore()) as client:
        assert type(client) is y.Client
        for op in reports.search():
            api = getattr(client, op.service + "_api")
            assert callable(getattr(api, op.name))
        for fn, args, name in [
            (client.groups.get, (1,), "get_group"),
            (client.groups.mine, (), "list_my_groups"),
            (client.groups.feed, (2,), "get_group_timeline"),
            (client.groups.search, ("abc",), "list_groups"),
            (client.users.search, ("abc",), "search_users"),
            (client.users.profile, (1,), "get_user"),
            (client.users.hima, (), "get_hima_users"),
            (client.calls.feed, (), "get_call_timeline"),
            (client.calls.details, (1,), "get_conference_call"),
            (client.chat.rooms, (), "get_main_chat_rooms"),
            (client.chat.send, (3, "hello"), "send_chat_message"),
        ]:
            row = next(op for op in reports.search() if op.name == name)
            api = getattr(client, row.service + "_api")
            signature = inspect.signature(getattr(api, name))
            mock = AsyncMock(return_value=object())
            setattr(api, name, mock)
            assert await fn(*args) is mock.return_value
            signature.bind(**mock.await_args.kwargs)


async def test_http_timeline_overlap_and_bound():
    requests = []

    def handler(url, method, body):
        query = parse_qs(urlsplit(url).query)
        requests.append(query)
        ids = [9, 8] if len(requests) == 1 else [8, 7, 6]
        return 200, json.dumps({"posts": [{"id": i} for i in ids]})

    async with serve(handler) as url:
        async with y.Client(base_url=url, cassandra_base_url=url) as client:
            client.set_tokens("stub", "")
            result = [p.id async for p in client.timeline.iter_posts(limit=3, page_size=2)]
    assert result == [9, 8, 7]
    assert requests[1]["from_post_id"] == ["8"]
    assert requests[1]["number"] == ["1"]


async def test_chat_history_stalled_and_empty():
    async with y.Client() as client:
        client.get_chat_messages = AsyncMock(return_value=y.MessagesResponse(
            messages=[y.RealmMessage(id=4), y.RealmMessage(id=5), y.RealmMessage()]))
        assert [m.id async for m in client.chat.history(1, limit=0)] == []
        assert [m.id async for m in client.chat.history(1)] == [4, 5]
        assert client.get_chat_messages.await_count == 2
        assert client.get_chat_messages.await_args.kwargs["from_message_id"] == 4
        with pytest.raises(ValueError):
            await anext(client.chat.history(1, page_size=0))
        with pytest.raises(ValueError):
            await client.chat.send(1, "  ")


async def test_media_post_is_atomic_on_incomplete_upload():
    async with y.Client() as client:
        client.create_post = AsyncMock()
        client.upload_post_images = AsyncMock(return_value=["one"])
        files = [object(), object()]
        with pytest.raises(ValueError):
            await client.timeline.post()
        with pytest.raises(ValueError):
            await client.timeline.post(images=files * 5)
        client.upload_post_images.assert_not_awaited()
        with pytest.raises(ValueError):
            await client.timeline.post(images=files)
        client.create_post.assert_not_awaited()
        client.upload_post_images.return_value = ["one", "two"]
        await client.timeline.post("写真", reply_to=9, images=files)
        args = client.create_post.await_args.kwargs
        inspect.signature(client.posts_api.create_post).bind(**args)
        assert args["attachment_2_filename"] == "two"
        assert args["in_reply_to"] == 9
        assert args["post_type"] is y.PostType.IMAGE


async def test_hook_dispatch_and_cleanup():
    seen = []

    async def connect(server):
        await server.send_welcome()
        msg = await server.received.get()
        await server.confirm(msg["identifier"])
        await server.push_event(msg["identifier"], "chat_deleted", {"room_id": 42})
        await server.idle()

    async with serve_ws(connect) as url:
        async with y.Client(base_url=url, event_stream_url=url.replace("http:", "ws:")) as client:
            client.set_tokens("stub", "")

            @client.hooks.on(y.Event)
            async def all_events(event):
                seen.append(type(event))

            @client.hooks.on(y.ChatDeletedEvent)
            async def stop(event):
                seen.append(event.room_id)
                raise RuntimeError("test stop")

            client.hooks.on(y.Event)(all_events)
            with pytest.raises(RuntimeError, match="test stop"):
                await asyncio.wait_for(client.hooks.listen(y.chat_room_channel()), 5)
            assert not client._event_streams
            client.hooks.remove(stop)
            await client.hooks.dispatch(y.ChatDeletedEvent(room_id=1))
            assert seen == [y.ChatDeletedEvent, 42, y.ChatDeletedEvent]


@pytest.mark.parametrize("nested", [True, False])
async def test_rtc_token_explicit_access_only(nested):
    raw = {"conference_call": {"agora_token": "legacy"}}
    (raw["conference_call"] if nested else raw)["agora_token_2"] = "rtc-example"
    async with y.Client() as client:
        dto = y.ConferenceCallResponse.from_dict(raw)
        assert client.calls.require_rtc_token(dto) == "rtc-example"
        for output in [str(dto), repr(dto), dto.to_json(), dto.model_dump_json()]:
            assert "rtc-example" not in output
        with pytest.raises(ValueError):
            client.calls.require_rtc_token(y.ConferenceCallResponse.from_dict(
                {"conference_call": {"agora_token": "legacy"}}))


def test_no_secrets_in_repr():
    assert "private" not in repr(y.Tokens("private", "private"))
    assert "private" not in repr(y.Session(access_token="private", refresh_token="private",
                                         device_uuid="private", oauth_key="private"))
