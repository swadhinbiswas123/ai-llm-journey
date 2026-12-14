"""Week 1 · Day 1 — Variables, strings, numbers, truthiness.

Replace every `raise NotImplementedError` with your own code.
Run the tests:  uv run pytest week1/test_day1_basics.py -v
"""


def greet(name: str, age: int) -> str:
    """Return a greeting built with an f-string.

    greet("Rahim", 25) -> "Hi, I'm Rahim and I'm 25 years old."
    """
    raise NotImplementedError


def clean_text(text: str) -> str:
    """Trim both ends, lowercase, and collapse any run of whitespace into ONE space.

    clean_text("  Hello    WORLD \n  again ") -> "hello world again"
    Hint: str.split() with no arguments already splits on any whitespace.
    """
    raise NotImplementedError


def word_count(text: str) -> int:
    """Count the words in text (words are separated by any whitespace).

    word_count("  one two   three ") -> 3
    word_count("") -> 0
    """
    raise NotImplementedError


def is_palindrome(text: str) -> bool:
    """True if text reads the same backwards, ignoring case and every
    character that is not a letter or digit.

    is_palindrome("A man, a plan, a canal: Panama") -> True
    is_palindrome("hello") -> False
    Hint: str.isalnum(), slicing with [::-1]
    """
    raise NotImplementedError


def split_bill(total: float, people: int, tip_percent: float = 0) -> float:
    """Add the tip to total, split it equally, and round to 2 decimals.

    split_bill(100, 4) -> 25.0
    split_bill(100, 3, tip_percent=10) -> 36.67
    Raise ValueError if people <= 0.
    """
    raise NotImplementedError


def truthy_values(values: list) -> list:
    """Return only the values Python treats as True, keeping their order.

    truthy_values([0, 1, "", "a", None, [], [0], {}, False, True]) -> [1, "a", [0], True]
    Then write a comment: which of these would behave differently in JavaScript?
    """
    raise NotImplementedError


def format_tokens(n: int) -> str:
    """Format an LLM token count for display.

    Below 1,000        -> the plain number:       950 -> "950"
    Below 1,000,000    -> thousands, 1 decimal:  1500 -> "1.5K"
    1,000,000 or more  -> millions, 1 decimal:   2_000_000 -> "2.0M"
    Raise ValueError for negative n.
    """
    raise NotImplementedError
