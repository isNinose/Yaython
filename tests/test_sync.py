"""Exercise the convenience client and legacy imports without external requests."""
import asyncio
import json
from unittest.mock import AsyncMock, patch

import pytest

import Yaython
import yaython
from ._server import serve


def test_api_imports():
    from yaython.api.posts_api import PostsApi
    from yaython.api_client import ApiClient
    from yaython.services.timeline import TimelineService
    from yaython.API.services.timeline import TimelineService as CurrentTimeline
    from yaython.auth import login_with_email
    from yaython.transport import Transport
    from yaython.upload import Upload

    assert PostsApi is Yaython.API.PostsApi is yaython.PostsApi
    assert ApiClient is yaython.ApiClient
    assert TimelineService is CurrentTimeline
    assert login_with_email is yaython.API.auth.login_with_email
    assert Transport is yaython.API.transport.Transport
    assert Upload is yaython.API.upload.Upload
    assert Yaython.Yay is yaython.Yay


async def test_login_and_read_local_http(monkeypatch):
    requests = []

    def handler(url, method, body):
        requests.append(url)
        if "login_with_email" in url:
            assert json.loads(body)["email"] == "demo@example.org"
            return 200, json.dumps({"access_token": "stub", "user_id": 42})
        if "timeline" in url:
            return 200, json.dumps({"posts": [{"id": 123, "text": "test"}]})
        return 404, "{}"

    def read():
        with Yaython.Yay("demo@example.org", "local-test") as client:
            assert client.user_id == 42
            assert client.get_timeline(number=1).posts[0].text == "test"
            assert client.timeline.feed(number=1).posts[0].id == 123
            assert [p.id for p in client.timeline.iter_posts(limit=1)] == [123]
            assert all(callable(getattr(client, op.name)) for op in Yaython.reports.search())
        client.close()
        with pytest.raises(RuntimeError, match="closed"):
            client.timeline.feed()

    async with serve(handler) as url:
        monkeypatch.setattr(yaython.sync, "Client", lambda **kw: yaython.Client(
            base_url=url, cassandra_base_url=url, **kw))
        await asyncio.to_thread(read)
    assert sum("login_with_email" in path for path in requests) == 1


def test_sync_login_failure_closes_client():
    with patch.object(yaython.Client, "login_with_email", new_callable=AsyncMock) as login, \
         patch.object(yaython.Client, "close", new_callable=AsyncMock) as close:
        login.side_effect = ValueError("invalid")
        with pytest.raises(ValueError, match="invalid"):
            Yaython.Yay("a", "b", two_fa_code="123456")
        login.assert_awaited_once_with(email="a", password="b", two_fa_code="123456")
        close.assert_awaited_once()


def test_sync_service_and_direct_methods():
    with patch.object(yaython.Client, "login_with_email", new_callable=AsyncMock), \
         patch.object(yaython.Client, "get_user", new_callable=AsyncMock) as get:
        get.return_value = object()
        client = Yaython.Yay("a", "b")
        try:
            assert client.users.profile(7) is get.return_value
            assert client.get_user(id=7) is get.return_value
            assert "get_user" in dir(client)
            assert "profile" in dir(client.users)
        finally:
            client.close()


async def test_sync_rejects_nested_event_loop():
    with pytest.raises(RuntimeError, match="async with"):
        Yaython.Yay("a", "b")
