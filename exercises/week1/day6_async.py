"""Week 1 · Day 6 — async/await with asyncio.

These are the exact patterns you'll use for LLM API calls in Stage 2:
run calls concurrently, time them out, retry them, and limit concurrency.
No real network here: `fake_fetch` simulates a slow API with asyncio.sleep.

Run the tests:  uv run pytest week1/test_day6_async.py -v
"""

import asyncio
from collections.abc import Awaitable, Callable


async def fake_fetch(url: str, delay: float) -> str:
    """Given helper (do not change): pretends to download `url` in `delay` seconds."""
    await asyncio.sleep(delay)
    return f"content of {url}"


async def fetch_all(requests: list[tuple[str, float]]) -> list[str]:
    """Fetch every (url, delay) CONCURRENTLY with fake_fetch and return the
    results in the same order as `requests`.

    Three requests of 0.2s each must take ~0.2s in total, not 0.6s.
    Hint: asyncio.gather
    """
    raise NotImplementedError


async def fetch_with_timeout(url: str, delay: float, timeout: float) -> str | None:
    """Like fake_fetch, but return None if it takes longer than `timeout` seconds.

    Hint: asyncio.wait_for, and catch TimeoutError
    """
    raise NotImplementedError


async def with_retry[T](
    make_call: Callable[[], Awaitable[T]],
    retries: int = 3,
    base_delay: float = 0.01,
) -> T:
    """Call `await make_call()`. If it raises, wait and try again — up to
    `retries` attempts in total. Wait base_delay, then 2x, then 4x ...
    (exponential backoff) between attempts.

    If every attempt fails, re-raise the LAST exception.
    Raise ValueError if retries < 1.
    """
    raise NotImplementedError


async def run_limited[T](
    calls: list[Callable[[], Awaitable[T]]],
    max_concurrent: int,
) -> list[T]:
    """Run all calls concurrently but never more than `max_concurrent` at the
    same time (APIs have rate limits!). Return results in the original order.

    Hint: asyncio.Semaphore
    """
    raise NotImplementedError


async def main() -> None:
    """Optional playground: run with  uv run week1/day6_async.py"""
    print(await fetch_all([("a.com", 0.3), ("b.com", 0.1)]))


if __name__ == "__main__":
    asyncio.run(main())
