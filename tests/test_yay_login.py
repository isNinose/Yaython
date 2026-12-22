"""Use only in-process servers and synthetic credentials for synchronous login."""
import asyncio
from urllib.parse import parse_qs
from unittest.mock import AsyncMock, patch

import pytest

import Yaython
import yaython
from Yaython import Yay

from ._server import serve


@pytest.mark.parametrize("access,refresh", [
    ("access", None), (None, "refresh"), ("", ""), ("invalid header", "refresh"),
    ("access", "refresh\r\n"), ("Bearer example", "refresh"),
])
def test_partial_pair_never_falls_back_to_password(access, refresh):
    with patch("yaython.sync.Client") as client:
        with pytest.raises(ValueError):
            Yay("sample@example.org", "dummy", access, refresh)
        client.assert_not_called()


@pytest.mark.parametrize("expired", [True, False])
async def test_sync_tokens_and_rotation(monkeypatch, expired):
    requests = []

    def handle(url, method, body, headers):
        requests.append((method, url))
        assert "do-not-send" not in body
        if method == "POST" and url.endswith("/oauth/token"):
            assert parse_qs(body)["refresh_token"] == ["sample-refresh"]
            return 200, '{"access_token":"updated","refresh_token":"rotated"}'
        if method == "GET" and "total_chat_request" in url:
            if expired and headers["Authorization"] == "Bearer sample-access":
                return 401, "{}"
            expected = "updated" if expired else "sample-access"
            assert headers["Authorization"] == "Bearer " + expected
            return 200, '{"total":0}'
        return 404, "{}"

    def read():
        assert Yay is Yaython.Yay is yaython.Yay and Yay.__name__ == "Yay"
        client = Yay("demo@example.org", "do-not-send", "sample-access", "sample-refresh")
        with client:
            assert client.current_email == "demo@example.org"
            assert client.user_id == 0
            assert client.tokens.refresh == ("rotated" if expired else "sample-refresh")
            assert client.tokens.access not in repr(client.tokens)
        with pytest.raises(RuntimeError, match="closed"):
            _ = client.tokens

    async with serve(handle) as url:
        monkeypatch.setattr(yaython.sync, "Client", lambda **kw: yaython.Client(
            base_url=url, cassandra_base_url=url, **kw))
        await asyncio.to_thread(read)
    assert not any("login_with_email" in path for _, path in requests)
    assert sum(method == "POST" for method, _ in requests) == int(expired)


async def test_rejected_tokens_no_password_retry(monkeypatch):
    calls = []

    def handle(url, method, body):
        calls.append(url)
        return 401, "{}"

    async with serve(handle) as url:
        monkeypatch.setattr(yaython.sync, "Client", lambda **kw: yaython.Client(
            base_url=url, cassandra_base_url=url, **kw))
        with pytest.raises(Yaython.APIError) as exc:
            await asyncio.to_thread(Yay, "demo@example.org", "unused", "invalid", "expired")
        assert exc.value.status == 401
    assert not any("login_with_email" in path for path in calls)
    assert sum("oauth/token" in path for path in calls) == 1


def test_no_password_required_with_token_pair():
    with patch.object(yaython.Client, "get_chat_request_count", new_callable=AsyncMock) as status:
        status.return_value = yaython.TotalChatRequestResponse(total=0)
        with Yay("demo@example.org", access_token="local", refresh_token="sample",
                 token_source="app") as client:
            assert client.tokens.access == "local"
        status.return_value = yaython.TotalChatRequestResponse()
        with pytest.raises(ValueError, match="confirm"):
            Yay("demo@example.org", None, "local", "sample")
