import json
import pytest
from main import (
    load_books,
    filter_available_books,
    generate_summary,
    save_summary
)


def test_load_books_success(tmp_path):
    file = tmp_path / "books.json"
    file.write_text('[{"title": "Python", "available": true}]')
    assert len(load_books(file)) == 1


def test_load_missing_file():
    assert load_books("missing.json") == []


def test_load_invalid_json(tmp_path):
    file = tmp_path / "invalid.json"
    file.write_text("invalid json")
    assert load_books(file) == []


def test_load_non_list_json(tmp_path):
    file = tmp_path / "books.json"
    file.write_text('{"title": "Python"}')
    assert load_books(file) == []


def test_filter_available_books():
    books = [
        {"title": "Python", "available": True},
        {"title": "Java", "available": False}
    ]
    assert len(filter_available_books(books)) == 1


def test_filter_invalid_input():
    assert filter_available_books("invalid") == []


def test_filter_empty_list():
    assert filter_available_books([]) == []


def test_filter_ignores_invalid_records():
    books = [
        {"title": "Python", "available": True},
        "invalid record",
        {"title": "Java", "available": False}
    ]
    assert len(filter_available_books(books)) == 1


def test_generate_summary():
    books = [
        {"title": "Python", "available": True},
        {"title": "Java", "available": False}
    ]
    assert generate_summary(books) == {
        "total_books": 2,
        "available_books": 1,
        "unavailable_books": 1
    }


def test_generate_summary_invalid_input():
    assert generate_summary("invalid") == {}


def test_generate_summary_empty_list():
    assert generate_summary([]) == {
        "total_books": 0,
        "available_books": 0,
        "unavailable_books": 0
    }


def test_save_summary_success(tmp_path):
    file = tmp_path / "summary.json"
    result = save_summary({"total_books": 3}, file)

    assert result is True
    assert json.loads(file.read_text()) == {"total_books": 3}


def test_save_summary_invalid_path():
    result = save_summary(
        {"total_books": 3},
        "Z:/invalid-folder/summary.json"
    )
    assert result is False