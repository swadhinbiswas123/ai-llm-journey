import json

import pytest
from day4_files_errors import (
    ConfigError,
    InvalidResponseError,
    count_lines,
    load_json,
    parse_int_list,
    parse_llm_response,
    safe_divide,
    save_json,
)


def test_safe_divide():
    assert safe_divide(10, 4) == 2.5
    assert safe_divide(1, 0) is None
    assert safe_divide(0, 5) == 0


def test_parse_int_list():
    assert parse_int_list("1, 2,3 , 40") == [1, 2, 3, 40]
    assert parse_int_list("-5,0") == [-5, 0]
    assert parse_int_list("") == []


def test_parse_int_list_names_bad_piece():
    with pytest.raises(ValueError, match="x"):
        parse_int_list("1, x, 3")


def test_count_lines(tmp_path):
    f = tmp_path / "notes.txt"
    f.write_text("a\nb\nc\n", encoding="utf-8")
    assert count_lines(f) == 3
    empty = tmp_path / "empty.txt"
    empty.write_text("", encoding="utf-8")
    assert count_lines(empty) == 0


def test_save_and_load_roundtrip(tmp_path):
    path = tmp_path / "nested" / "dir" / "config.json"
    data = {"name": "স্বাধীন", "stage": 1, "topics": ["python", "sql"]}
    save_json(data, path)
    text = path.read_text(encoding="utf-8")
    assert "স্বাধীন" in text, "use ensure_ascii=False"
    assert "\n  " in text, "use indent=2"
    assert load_json(path) == data


def test_load_json_missing_file(tmp_path):
    with pytest.raises(ConfigError):
        load_json(tmp_path / "nope.json")


def test_load_json_invalid_json_is_chained(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text("{not json", encoding="utf-8")
    with pytest.raises(ConfigError) as info:
        load_json(bad)
    assert isinstance(info.value.__cause__, json.JSONDecodeError), (
        "use `raise ... from err`"
    )


@pytest.mark.parametrize(
    "raw",
    [
        '{"answer": "Paris", "confidence": 0.93}',
        '```json\n{"answer": "Paris", "confidence": 0.93}\n```',
        '```\n{"answer": "Paris", "confidence": 0.93}\n```',
        '  \n```json\n  {"answer": "Paris", "confidence": 0.93}  \n```\n ',
    ],
)
def test_parse_llm_response_ok(raw):
    assert parse_llm_response(raw) == {"answer": "Paris", "confidence": 0.93}


def test_parse_llm_response_accepts_int_confidence():
    assert parse_llm_response('{"answer": "yes", "confidence": 1}')["confidence"] == 1


@pytest.mark.parametrize(
    "raw",
    [
        "Sure! The answer is Paris.",  # not JSON
        "[1, 2, 3]",  # not an object
        '{"confidence": 0.5}',  # answer missing
        '{"answer": "", "confidence": 0.5}',  # empty answer
        '{"answer": 42, "confidence": 0.5}',  # answer not a string
        '{"answer": "Paris"}',  # confidence missing
        '{"answer": "Paris", "confidence": "high"}',
        '{"answer": "Paris", "confidence": 1.5}',
        '{"answer": "Paris", "confidence": -0.1}',
    ],
)
def test_parse_llm_response_invalid(raw):
    with pytest.raises(InvalidResponseError):
        parse_llm_response(raw)
