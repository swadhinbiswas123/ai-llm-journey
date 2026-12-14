import asyncio
import time

import pytest
from day6_async import fetch_all, fetch_with_timeout, run_limited, with_retry


def run(coro):
    return asyncio.run(coro)


def test_fetch_all_order_and_content():
    result = run(fetch_all([("a.com", 0.05), ("b.com", 0.01), ("c.com", 0.03)]))
    assert result == ["content of a.com", "content of b.com", "content of c.com"]


def test_fetch_all_is_concurrent():
    start = time.perf_counter()
    run(fetch_all([("a", 0.2), ("b", 0.2), ("c", 0.2)]))
    elapsed = time.perf_counter() - start
    assert elapsed < 0.4, f"took {elapsed:.2f}s — requests ran one after another"


def test_fetch_all_empty():
    assert run(fetch_all([])) == []


def test_fetch_with_timeout():
    assert (
        run(fetch_with_timeout("fast.com", 0.01, timeout=0.5)) == "content of fast.com"
    )
    start = time.perf_counter()
    assert run(fetch_with_timeout("slow.com", 1.0, timeout=0.05)) is None
    assert time.perf_counter() - start < 0.5, "should give up at the timeout"


def test_with_retry_succeeds_after_failures():
    attempts = 0

    async def flaky():
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise ConnectionError("temporary")
        return "ok"

    assert run(with_retry(flaky, retries=3)) == "ok"
    assert attempts == 3


def test_with_retry_reraises_last_error():
    attempts = 0

    async def always_fails():
        nonlocal attempts
        attempts += 1
        raise ConnectionError(f"fail {attempts}")

    with pytest.raises(ConnectionError, match="fail 2"):
        run(with_retry(always_fails, retries=2))
    assert attempts == 2


def test_with_retry_backoff_waits():
    async def always_fails():
        raise RuntimeError("x")

    start = time.perf_counter()
    with pytest.raises(RuntimeError):
        run(with_retry(always_fails, retries=3, base_delay=0.05))
    # waits 0.05 + 0.10 between the three attempts
    assert time.perf_counter() - start >= 0.14, (
        "use exponential backoff between attempts"
    )


def test_with_retry_bad_retries():
    async def ok():
        return 1

    with pytest.raises(ValueError):
        run(with_retry(ok, retries=0))


def test_run_limited_respects_limit_and_order():
    running = 0
    peak = 0

    def make(i):
        async def call():
            nonlocal running, peak
            running += 1
            peak = max(peak, running)
            await asyncio.sleep(0.02)
            running -= 1
            return i * 10

        return call

    result = run(run_limited([make(i) for i in range(8)], max_concurrent=3))
    assert result == [i * 10 for i in range(8)]
    assert peak <= 3, f"{peak} calls ran at once, limit was 3"
    assert peak == 3, "calls should still run concurrently up to the limit"
