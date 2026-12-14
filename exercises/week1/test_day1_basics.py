import pytest
from day1_basics import (
    clean_text,
    format_tokens,
    greet,
    is_palindrome,
    split_bill,
    truthy_values,
    word_count,
)


def test_greet():
    assert greet("Rahim", 25) == "Hi, I'm Rahim and I'm 25 years old."
    assert greet("Ada", 36) == "Hi, I'm Ada and I'm 36 years old."


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("  Hello    WORLD \n  again ", "hello world again"),
        ("Python", "python"),
        ("\t tabs\tand\nnewlines  ", "tabs and newlines"),
        ("   ", ""),
    ],
)
def test_clean_text(raw, expected):
    assert clean_text(raw) == expected


@pytest.mark.parametrize(
    "text, expected",
    [("  one two   three ", 3), ("", 0), ("single", 1), ("a\nb\tc d", 4)],
)
def test_word_count(text, expected):
    assert word_count(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("A man, a plan, a canal: Panama", True),
        ("racecar", True),
        ("No 'x' in Nixon", True),
        ("hello", False),
        ("12321", True),
        ("", True),
    ],
)
def test_is_palindrome(text, expected):
    assert is_palindrome(text) is expected


def test_split_bill():
    assert split_bill(100, 4) == 25.0
    assert split_bill(100, 3, tip_percent=10) == 36.67
    assert split_bill(0, 2) == 0.0


@pytest.mark.parametrize("people", [0, -1])
def test_split_bill_rejects_bad_people(people):
    with pytest.raises(ValueError):
        split_bill(100, people)


def test_truthy_values():
    values = [0, 1, "", "a", None, [], [0], {}, False, True]
    assert truthy_values(values) == [1, "a", [0], True]


@pytest.mark.parametrize(
    "n, expected",
    [
        (0, "0"),
        (950, "950"),
        (999, "999"),
        (1000, "1.0K"),
        (1500, "1.5K"),
        (128_000, "128.0K"),
        (1_000_000, "1.0M"),
        (2_000_000, "2.0M"),
    ],
)
def test_format_tokens(n, expected):
    assert format_tokens(n) == expected


def test_format_tokens_rejects_negative():
    with pytest.raises(ValueError):
        format_tokens(-5)
