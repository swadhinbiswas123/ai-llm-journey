"""Week 1 · Day 4 — Exceptions, files, JSON, pathlib.

Use pathlib.Path and `with open(...)` everywhere.
Run the tests:  uv run pytest week1/test_day4_files_errors.py -v
"""

import json  # noqa: F401
from pathlib import Path


class ConfigError(Exception):
    """Raised when a config file is missing or is not valid JSON."""


class InvalidResponseError(Exception):
    """Raised when an LLM response cannot be turned into the expected dict."""


def safe_divide(a: float, b: float) -> float | None:
    """Return a / b, or None when b is zero. Use try/except, not an if.

    safe_divide(10, 4) -> 2.5
    safe_divide(1, 0)  -> None
    """
    raise NotImplementedError


def parse_int_list(text: str) -> list[int]:
    """Parse comma-separated integers (spaces allowed).

    parse_int_list("1, 2,3 , 40") -> [1, 2, 3, 40]
    parse_int_list("") -> []
    If a piece is not an integer, raise ValueError whose message CONTAINS that
    piece, e.g. parse_int_list("1, x, 3") -> ValueError("invalid integer: 'x'")
    """
    raise NotImplementedError


def count_lines(path: str | Path) -> int:
    """Number of lines in a text file (read it with a `with` block)."""
    raise NotImplementedError


def save_json(data: dict, path: str | Path) -> None:
    """Write data as pretty JSON (indent=2). Non-ASCII text such as Bangla
    must be stored as-is, not as \\u escapes (look at ensure_ascii).
    Create missing parent folders. Use encoding="utf-8".
    """
    raise NotImplementedError


def load_json(path: str | Path) -> dict:
    """Read a JSON file and return the dict.

    - missing file   -> raise ConfigError
    - invalid JSON   -> raise ConfigError
    Chain the original error:  raise ConfigError(...) from err
    """
    raise NotImplementedError


def parse_llm_response(raw: str) -> dict:
    """LLMs often wrap JSON in a markdown code fence, like:

        ```json
        {"answer": "Paris", "confidence": 0.93}
        ```

    Return the parsed dict. The fence (with or without "json") is optional, and
    there may be whitespace around everything.

    Validate the result, raising InvalidResponseError when:
    - the text is not valid JSON, or not a JSON object
    - "answer" is missing or not a non-empty string
    - "confidence" is missing, not a number, or outside 0..1
    """
    raise NotImplementedError
