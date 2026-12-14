"""Week 1 · Day 3 — Functions (*args, closures) and OOP (classes, properties,
custom exceptions, dataclasses, dunder methods).

Run the tests:  uv run pytest week1/test_day3_oop.py -v
"""

from dataclasses import dataclass  # noqa: F401  (you will need this for Message)

# ---------------------------------------------------------------- functions


def average(*nums: float) -> float:
    """Average of any number of arguments.

    average(1, 2, 3) -> 2.0
    Raise ValueError when called with no arguments.
    """
    raise NotImplementedError


def make_counter(start: int = 0):
    """Return a function that returns start+1, start+2, ... on each call (a closure).

    c = make_counter(10); c() -> 11; c() -> 12
    Two counters must not share state.
    Hint: `nonlocal`
    """
    raise NotImplementedError


# ---------------------------------------------------------------- BankAccount


class InsufficientFundsError(Exception):
    """Raised when a withdrawal is larger than the balance."""


class BankAccount:
    """A simple bank account.

    acc = BankAccount("Rahim", 100)
    acc.deposit(50)        # balance 150
    acc.withdraw(30)       # balance 120
    acc.balance            # 120 — read-only property (acc.balance = 5 must fail)
    acc.history            # [("deposit", 50), ("withdraw", 30)]
    repr(acc)              # "BankAccount(owner='Rahim', balance=120)"

    Rules:
    - deposit/withdraw amount must be > 0, otherwise ValueError
    - withdrawing more than the balance raises InsufficientFundsError
      and leaves the balance unchanged
    - the initial balance is not part of history
    """

    def __init__(self, owner: str, balance: float = 0):
        raise NotImplementedError


# ---------------------------------------------------------------- Chat history
# This is exactly the shape of data you'll send to LLM APIs in Stage 2.

VALID_ROLES = {"system", "user", "assistant"}


# TODO: make Message a @dataclass with two fields: role: str, content: str
class Message:
    pass


class ChatHistory:
    """Stores chat messages in order.

    h = ChatHistory()
    h.add("user", "Hi")                 # returns the Message it created
    h.add("assistant", "Hello!")
    len(h)                              # 2
    h.last(1)                           # [Message(role="assistant", content="Hello!")]
    h.to_list()                         # [{"role": "user", "content": "Hi"}, {...}]
    h.total_chars()                     # 8  (sum of len(content))

    - add() raises ValueError if role is not in VALID_ROLES
    - add() raises ValueError if content is empty or only whitespace
    - last(n) returns at most n messages; last(0) -> []
    """

    def __init__(self):
        raise NotImplementedError
