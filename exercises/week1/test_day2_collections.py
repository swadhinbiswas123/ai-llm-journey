import copy

import pytest
from day2_collections import (
    chunk_list,
    group_by_first_letter,
    invert_dict,
    merge_configs,
    squares_of_evens,
    top_n_words,
    unique_in_order,
    word_frequencies,
)


def test_squares_of_evens():
    assert squares_of_evens([1, 2, 3, 4]) == [4, 16]
    assert squares_of_evens([]) == []
    assert squares_of_evens([1, 3, 5]) == []
    assert squares_of_evens([-2, 0]) == [4, 0]


def test_unique_in_order():
    assert unique_in_order([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert unique_in_order(["b", "a", "b"]) == ["b", "a"]
    assert unique_in_order([]) == []


def test_word_frequencies():
    assert word_frequencies("The cat. The hat!") == {"the": 2, "cat": 1, "hat": 1}
    assert word_frequencies("") == {}
    assert word_frequencies("Go, go, GO!") == {"go": 3}


def test_top_n_words():
    assert top_n_words("b a b c a b", 2) == [("b", 3), ("a", 2)]
    # tie between "x" and "y" -> alphabetical
    assert top_n_words("y x y x z", 3) == [("x", 2), ("y", 2), ("z", 1)]
    assert top_n_words("one", 5) == [("one", 1)]


def test_group_by_first_letter():
    assert group_by_first_letter(["Apple", "avocado", "banana", ""]) == {
        "a": ["Apple", "avocado"],
        "b": ["banana"],
    }
    assert group_by_first_letter([]) == {}


def test_invert_dict():
    assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}
    assert invert_dict({}) == {}


def test_invert_dict_duplicate_values():
    with pytest.raises(ValueError):
        invert_dict({"a": 1, "b": 1})


def test_chunk_list():
    assert chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert chunk_list([1, 2, 3], 3) == [[1, 2, 3]]
    assert chunk_list([1, 2], 5) == [[1, 2]]
    assert chunk_list([], 3) == []


@pytest.mark.parametrize("size", [0, -2])
def test_chunk_list_bad_size(size):
    with pytest.raises(ValueError):
        chunk_list([1, 2, 3], size)


def test_merge_configs():
    base = {"model": {"name": "small", "temp": 0.7}, "retries": 3}
    override = {"model": {"name": "large"}, "timeout": 30}
    base_before = copy.deepcopy(base)
    override_before = copy.deepcopy(override)

    result = merge_configs(base, override)

    assert result == {
        "model": {"name": "large", "temp": 0.7},
        "retries": 3,
        "timeout": 30,
    }
    assert base == base_before, "base must not be modified"
    assert override == override_before, "override must not be modified"


def test_merge_configs_result_is_independent():
    base = {"model": {"name": "small"}}
    result = merge_configs(base, {})
    result["model"]["name"] = "changed"
    assert base["model"]["name"] == "small", (
        "result must not share nested dicts with base"
    )


def test_merge_configs_non_dict_replaces_dict():
    assert merge_configs({"a": {"x": 1}}, {"a": 5}) == {"a": 5}
