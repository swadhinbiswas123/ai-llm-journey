"""Week 1 · Day 2 — Lists, dicts, sets, tuples, comprehensions.

Try to use a comprehension wherever it keeps the code readable.
Run the tests:  uv run pytest week1/test_day2_collections.py -v
"""


def squares_of_evens(nums: list[int]) -> list[int]:
    """Squares of the even numbers, in order. Use ONE list comprehension.

    squares_of_evens([1, 2, 3, 4]) -> [4, 16]
    """
    raise NotImplementedError


def unique_in_order(items: list) -> list:
    """Remove duplicates but keep the order of first appearance.

    unique_in_order([3, 1, 3, 2, 1]) -> [3, 1, 2]
    (Why does list(set(items)) not work here?)
    """
    raise NotImplementedError


def word_frequencies(text: str) -> dict[str, int]:
    """Count each word. Lowercase everything and drop every character that is
    not a letter, digit or whitespace before splitting.

    word_frequencies("The cat. The hat!") -> {"the": 2, "cat": 1, "hat": 1}
    """
    raise NotImplementedError


def top_n_words(text: str, n: int) -> list[tuple[str, int]]:
    """The n most frequent words as (word, count) tuples.
    Sort by count (highest first); break ties alphabetically.

    top_n_words("b a b c a b", 2) -> [("b", 3), ("a", 2)]
    Hint: sorted(..., key=lambda pair: (-pair[1], pair[0]))
    """
    raise NotImplementedError


def group_by_first_letter(words: list[str]) -> dict[str, list[str]]:
    """Group words by their lowercase first letter, keeping input order.
    Skip empty strings.

    group_by_first_letter(["Apple", "avocado", "banana", ""]) ->
        {"a": ["Apple", "avocado"], "b": ["banana"]}
    """
    raise NotImplementedError


def invert_dict(d: dict) -> dict:
    """Swap keys and values.

    invert_dict({"a": 1, "b": 2}) -> {1: "a", 2: "b"}
    Raise ValueError if two keys share the same value.
    """
    raise NotImplementedError


def chunk_list(items: list, size: int) -> list[list]:
    """Split items into consecutive chunks of `size` (the last may be shorter).
    This is the core idea behind "chunking" documents for RAG in Stage 2.

    chunk_list([1, 2, 3, 4, 5], 2) -> [[1, 2], [3, 4], [5]]
    Raise ValueError if size <= 0.
    """
    raise NotImplementedError


def merge_configs(base: dict, override: dict) -> dict:
    """Challenge: deep-merge two config dicts and return a NEW dict.

    - keys only in one dict are kept
    - if both values are dicts, merge them recursively
    - otherwise the value from `override` wins
    - `base` and `override` must NOT be modified

    merge_configs({"model": {"name": "small", "temp": 0.7}, "retries": 3},
                  {"model": {"name": "large"}})
      -> {"model": {"name": "large", "temp": 0.7}, "retries": 3}
    """
    raise NotImplementedError
