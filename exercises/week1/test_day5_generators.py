import inspect
import itertools

import day5_generators
import pytest
from day5_generators import Fibonacci, batched, countdown, read_rows, running_total


def test_countdown():
    assert inspect.isgeneratorfunction(countdown)
    assert list(countdown(3)) == [3, 2, 1]
    assert list(countdown(0)) == []


def test_running_total():
    assert inspect.isgeneratorfunction(running_total)
    assert list(running_total([1, 2, 3, 4])) == [1, 3, 6, 10]
    assert list(running_total([])) == []


def test_batched():
    assert list(batched(range(5), 2)) == [[0, 1], [2, 3], [4]]
    assert list(batched([], 3)) == []
    assert list(batched("abc", 3)) == [["a", "b", "c"]]


def test_batched_works_on_infinite_iterables():
    first_two = list(itertools.islice(batched(itertools.count(), 3), 2))
    assert first_two == [[0, 1, 2], [3, 4, 5]]


def test_batched_bad_size():
    with pytest.raises(ValueError):
        list(batched([1, 2], 0))


def test_read_rows_is_lazy(tmp_path):
    f = tmp_path / "scores.csv"
    f.write_text("name,score\nRahim,90\nAda,85\n", encoding="utf-8")
    rows = read_rows(f)
    assert inspect.isgenerator(rows)
    assert next(rows) == {"name": "Rahim", "score": "90"}
    assert list(rows) == [{"name": "Ada", "score": "85"}]


def test_fibonacci_iterator():
    assert list(Fibonacci(10)) == [0, 1, 1, 2, 3, 5, 8]
    assert list(Fibonacci(0)) == [0]
    it = iter(Fibonacci(1))
    assert next(it) == 0
    assert hasattr(Fibonacci, "__next__"), "implement __next__ (no yield)"
    assert not inspect.isgeneratorfunction(Fibonacci.__iter__)


def _public_callables():
    for name, obj in vars(day5_generators).items():
        if inspect.isfunction(obj) and obj.__module__ == day5_generators.__name__:
            yield name, obj
        if inspect.isclass(obj) and obj.__module__ == day5_generators.__name__:
            for mname in ("__init__", "__iter__", "__next__"):
                if mname in vars(obj):
                    yield f"{name}.{mname}", vars(obj)[mname]


@pytest.mark.parametrize("name, fn", list(_public_callables()))
def test_everything_has_type_hints(name, fn):
    sig = inspect.signature(fn)
    for p in sig.parameters.values():
        if p.name == "self":
            continue
        assert p.annotation is not inspect.Parameter.empty, (
            f"{name}: add a hint for '{p.name}'"
        )
    assert sig.return_annotation is not inspect.Signature.empty, (
        f"{name}: add a return type"
    )
