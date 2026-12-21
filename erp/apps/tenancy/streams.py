"""Deferred iteration and the complete close lifecycle use their origin context."""
import asyncio
from contextvars import copy_context
from functools import wraps


def bind_stream_response(response):
    if not getattr(response, "streaming", False) or getattr(response, "_company_context_bound", False):
        return response
    origin = copy_context()
    content = response.streaming_content
    closing_response = False
    if response.is_async:
        iterator = aiter(content)

        async def invoke(method):
            return await method()

        async def run(method):
            # Reuse the producer Context so generator tokens remain valid
            # across chunks, cancellation and finalization.
            return await asyncio.create_task(invoke(method), context=origin)

        async def body():
            try:
                while True:
                    try:
                        chunk = await run(iterator.__anext__)
                    except StopAsyncIteration:
                        break
                    yield chunk
            finally:
                if hasattr(iterator, "aclose"):
                    await run(iterator.aclose)
    else:
        iterator = iter(content)

        def body():
            try:
                while True:
                    try:
                        chunk = origin.run(next, iterator)
                    except StopIteration:
                        break
                    yield chunk
            finally:
                if hasattr(iterator, "close"):
                    if closing_response:
                        iterator.close()  # The whole close already entered origin.
                    else:
                        origin.run(iterator.close)
    response.streaming_content = body()
    original_close = response.close

    def close_in_origin():
        nonlocal closing_response
        closing_response = True
        try:
            # Includes original file/generator closers and request_finished.
            return original_close()
        finally:
            closing_response = False

    @wraps(original_close)
    def close():
        if closing_response or response.closed:
            return
        return origin.run(close_in_origin)

    response.close = close
    response._company_context_bound = True
    return response
