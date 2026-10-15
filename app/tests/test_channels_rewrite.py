import asyncio
import json
from pathlib import Path

import jsonschema
import pytest

from api import completions


def test_completion_stream_forwards_worker_deltas(monkeypatch):
    async def fake_process(*, request_data, **_kwargs):
        await request_data["_emit"]("started", {"model": "model-1"})
        await request_data["_emit"]("delta", {"delta": "hello"})
        await request_data["_emit"]("completed", {})
        return "hello", []

    monkeypatch.setattr(completions, "process_chat_completion_internal", fake_process)

    async def collect():
        return [
            chunk
            async for chunk in completions._stream_completion(
                {"messages": [{"role": "user", "content": "hi"}]},
                None,
                "chatcmpl-test",
                False,
            )
        ]

    chunks = asyncio.run(collect())
    assert any('"content":"hello"' in chunk for chunk in chunks)
    assert chunks[-1] == "data: [DONE]\n\n"


def test_outbox_conflicts_are_not_acknowledged_as_duplicate_delivery(monkeypatch):
    from botocore.exceptions import ClientError
    from channels.execution_models import DiscordOutboundMessage
    from channels.execution_store import ExecutionStore

    store = ExecutionStore()
    message = DiscordOutboundMessage("outbound", "channel", "conversation", idempotency_key="turn")
    response = {"Error": {"Code": "TransactionCanceledException"}, "CancellationReasons": []}

    def fail(_items):
        raise ClientError(response, "TransactWriteItems")

    monkeypatch.setattr(store, "_transact_put_items", fail)
    for reasons in ([], ["TransactionConflict"], ["ConditionalCheckFailed", "ThrottlingError"]):
        response["CancellationReasons"] = [{"Code": reason} for reason in reasons]
        with pytest.raises(ClientError):
            store._put_outbound_message_sync(message)
    response["CancellationReasons"] = [{"Code": "None"}, {"Code": "ConditionalCheckFailed"}]
    assert store._put_outbound_message_sync(message) is False


def test_drain_of_empty_outbox_takes_no_lock(monkeypatch):
    from channels import outbound_queue

    calls = []

    class Store:
        async def query_outbox(self, channel_id, limit=10):
            calls.append(("query", channel_id))
            return []

        async def acquire_outbound_lock(self, *args):
            calls.append(("acquire",))
            return True

        async def release_outbound_lock(self, *args):
            calls.append(("release",))
            return True

    monkeypatch.setattr(outbound_queue, "get_execution_store", lambda: Store())
    asyncio.run(outbound_queue._drain_channel("123"))
    assert calls == [("query", "123")]


def test_delivery_reconciliation_sweeps_outboxes_only_at_startup(monkeypatch):
    from channels import channel_coordinator

    sweeps = []
    ticks = []

    async def sweep():
        sweeps.append(1)

    class Service:
        async def list(self, undelivered):
            ticks.append(1)
            if len(ticks) == 3:
                raise asyncio.CancelledError
            return []

    async def no_sleep(_seconds):
        return None

    monkeypatch.setattr(channel_coordinator, "drain_discord_outboxes_once", sweep)
    monkeypatch.setattr(channel_coordinator, "get_execution_service", lambda: Service())
    monkeypatch.setattr(channel_coordinator.asyncio, "sleep", no_sleep)
    with pytest.raises(asyncio.CancelledError):
        asyncio.run(channel_coordinator.recover_deliveries())
    assert sweeps == [1]
    assert len(ticks) == 3
