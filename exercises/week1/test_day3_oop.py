import dataclasses

import pytest
from day3_oop import (
    BankAccount,
    ChatHistory,
    InsufficientFundsError,
    Message,
    average,
    make_counter,
)

# ---------------------------------------------------------------- functions


def test_average():
    assert average(1, 2, 3) == 2.0
    assert average(5) == 5.0
    assert average(1.5, 2.5) == 2.0


def test_average_no_args():
    with pytest.raises(ValueError):
        average()


def test_make_counter():
    c = make_counter(10)
    assert c() == 11
    assert c() == 12
    d = make_counter()
    assert d() == 1
    assert c() == 13, "counters must not share state"


# ---------------------------------------------------------------- BankAccount


def test_bank_account_basic_flow():
    acc = BankAccount("Rahim", 100)
    acc.deposit(50)
    acc.withdraw(30)
    assert acc.balance == 120
    assert acc.history == [("deposit", 50), ("withdraw", 30)]
    assert repr(acc) == "BankAccount(owner='Rahim', balance=120)"


def test_bank_account_default_balance():
    assert BankAccount("Ada").balance == 0


def test_balance_is_read_only():
    acc = BankAccount("Rahim", 10)
    with pytest.raises(AttributeError):
        acc.balance = 1_000_000


@pytest.mark.parametrize("amount", [0, -10])
def test_invalid_amounts(amount):
    acc = BankAccount("Rahim", 100)
    with pytest.raises(ValueError):
        acc.deposit(amount)
    with pytest.raises(ValueError):
        acc.withdraw(amount)


def test_insufficient_funds():
    acc = BankAccount("Rahim", 50)
    with pytest.raises(InsufficientFundsError):
        acc.withdraw(80)
    assert acc.balance == 50
    assert acc.history == []


def test_insufficient_funds_is_an_exception():
    assert issubclass(InsufficientFundsError, Exception)


# ---------------------------------------------------------------- ChatHistory


def test_message_is_dataclass():
    assert dataclasses.is_dataclass(Message)
    m = Message(role="user", content="Hi")
    assert m.role == "user" and m.content == "Hi"
    assert m == Message("user", "Hi")


def test_chat_history_flow():
    h = ChatHistory()
    first = h.add("user", "Hi")
    h.add("assistant", "Hello!")
    assert first == Message("user", "Hi")
    assert len(h) == 2
    assert h.last(1) == [Message("assistant", "Hello!")]
    assert h.last(5) == [Message("user", "Hi"), Message("assistant", "Hello!")]
    assert h.last(0) == []
    assert h.to_list() == [
        {"role": "user", "content": "Hi"},
        {"role": "assistant", "content": "Hello!"},
    ]
    assert h.total_chars() == 8


def test_chat_history_invalid_role():
    with pytest.raises(ValueError):
        ChatHistory().add("robot", "beep")


@pytest.mark.parametrize("content", ["", "   ", "\n"])
def test_chat_history_empty_content(content):
    with pytest.raises(ValueError):
        ChatHistory().add("user", content)


def test_histories_are_independent():
    a, b = ChatHistory(), ChatHistory()
    a.add("user", "only in a")
    assert len(b) == 0
