"""Week 1 · Day 5 — Iterators, generators, type hints.

Every function and method here MUST have full type hints
(a test checks this). Use `yield` for the generator functions.
Run the tests:  uv run pytest week1/test_day5_generators.py -v
"""

import csv  # noqa: F401
from collections.abc import Iterable, Iterator  # noqa: F401
from pathlib import Path  # noqa: F401


def countdown(n):
    """Generator: yield n, n-1, ..., 1.

    list(countdown(3)) -> [3, 2, 1]
    """
    raise NotImplementedError


def running_total(nums):
    """Generator: yield the cumulative sum after each number.

    list(running_total([1, 2, 3, 4])) -> [1, 3, 6, 10]
    """
    raise NotImplementedError


def batched(items, n):
    """Generator: yield LISTS of up to n items from any iterable (even an
    endless one) — the way you'd send records to an API in batches.

    list(batched(range(5), 2)) -> [[0, 1], [2, 3], [4]]
    Raise ValueError if n < 1 (raising it on the first next() is fine).
    Do not convert `items` to a list first: it may be infinite.
    """
    raise NotImplementedError


def read_rows(path):
    """Generator: lazily yield each row of a CSV file as a dict (csv.DictReader).

    Must not read the whole file into memory at once.
    """
    raise NotImplementedError


class Fibonacci:
    """Iterator class (implement __iter__ and __next__, no `yield`):
    Fibonacci numbers 0, 1, 1, 2, 3, 5, ... that are <= limit.

    list(Fibonacci(10)) -> [0, 1, 1, 2, 3, 5, 8]
    """

    def __init__(self, limit):
        raise NotImplementedError
