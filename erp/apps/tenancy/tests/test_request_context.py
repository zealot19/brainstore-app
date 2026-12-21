"""Audit identity must be isolated across concurrent asynchronous requests."""
import asyncio
from types import SimpleNamespace

from apps.core import context


def test_request_identity_is_task_local_and_restores_nested_actor():
    async def work(name):
        request = SimpleNamespace(user=SimpleNamespace(is_authenticated=True, username=name), company=name)
        context.set_request(request)
        try:
            request_id = context.get_request_id()
            with context.acting_as(user=name + "-actor", company=name + "-company"):
                await asyncio.sleep(0)
                assert context.get_user() == name + "-actor"
                assert context.get_company() == name + "-company"
            assert context.get_user() is request.user
            assert context.get_company() == name
            assert context.get_request_id() == request_id
            return request_id
        finally:
            context.clear()
    async def run():
        return await asyncio.gather(work("amour"), work("moghamo"))
    first, second = asyncio.run(run())
    assert first != second
    assert context.get_request() is None
