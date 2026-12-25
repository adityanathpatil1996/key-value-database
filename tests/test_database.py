import pytest
from database.engine import Database
from database.exceptions import (
    InvalidKeyError,
    InvalidValueError,
    KeyNotFoundError,
    DataCorruptionError
)


def test_set_and_get(tmp_path):

    database_path = tmp_path / "test_database.json"

    database = Database(database_path)

    database.set("language", "Python")

    result = database.get("language")

    assert result == "Python"


def test_delete(tmp_path):

    database_path = tmp_path / "test_database.json"

    database = Database(database_path)

    database.set("language", "Python")

    database.delete("language")

    assert database.exists("language") is False


def test_exists(tmp_path):

    database_path = tmp_path / "test_database.json"

    database = Database(database_path)

    database.set("language", "Python")

    assert database.exists("language") is True
    assert database.exists("version") is False


def test_get_all(tmp_path):

    database_path = tmp_path / "test_database.json"

    database = Database(database_path)

    database.set("language", "Python")
    database.set("version", 3)

    result = database.get_all()

    assert result == {
        "language": "Python",
        "version": 3
    }


def test_invalid_key(tmp_path):

    database_path = tmp_path / "test_database.json"

    database = Database(database_path)

    with pytest.raises(InvalidKeyError):
        database.set("", "Python")

    with pytest.raises(InvalidKeyError):
        database.set("   ", "Python")

    with pytest.raises(InvalidKeyError):
        database.set(123, "Python")


def test_invalid_value(tmp_path):

    database_path = tmp_path / "test_database.json"

    database = Database(database_path)

    with pytest.raises(InvalidValueError):
        database.set("invalid", {1, 2, 3})

    with pytest.raises(InvalidValueError):
        database.set("invalid", float("nan"))

    with pytest.raises(InvalidValueError):
        database.set("invalid", float("inf"))

    with pytest.raises(InvalidValueError):
        database.set("invalid", float("-inf"))


def test_missing_key(tmp_path):

    database_path = tmp_path / "test_database.json"

    database = Database(database_path)

    with pytest.raises(KeyNotFoundError):
        database.get("Programming")

    with pytest.raises(KeyNotFoundError):
        database.delete("Programming")


def test_persistence(tmp_path):

    database_path = tmp_path / "test_database.json"

    first_database = Database(database_path)

    first_database.set("language", "Python")

    second_database = Database(database_path)

    assert second_database.get("language") == "Python"


def test_get_all_returns_copy(tmp_path):

    database_path = tmp_path / "test_database.json"

    database = Database(database_path)

    database.set("user", {
        "name": "Alex",
        "skills": ["Python", "SQL"]
    })

    result = database.get_all()

    result["user"]["skills"].append("Docker")

    assert database.get("user") == {
        "name": "Alex",
        "skills": ["Python", "SQL"]
    }


def test_corrupted_database(tmp_path):

    database_path = tmp_path / "test_database.json"

    database_path.write_text(
        "invalid json",
        encoding="utf-8"
    )

    with pytest.raises(DataCorruptionError):
        Database(database_path)


def test_invalid_database_structure(tmp_path):

    database_path = tmp_path / "test_database.json"

    database_path.write_text(
        '["Python", "Java"]',
        encoding="utf-8"
    )

    with pytest.raises(DataCorruptionError):
        Database(database_path)


def test_invalid_key_in_get(tmp_path):

    database_path = tmp_path / "test_database.json"

    database = Database(database_path)

    with pytest.raises(InvalidKeyError):
        database.get("   ")

    with pytest.raises(InvalidKeyError):
        database.get(123)


def test_invalid_key_in_delete(tmp_path):

    database_path = tmp_path / "test_database.json"

    database = Database(database_path)

    with pytest.raises(InvalidKeyError):
        database.delete("   ")

    with pytest.raises(InvalidKeyError):
        database.delete(123)


def test_invalid_key_in_exists(tmp_path):

    database_path = tmp_path / "test_database.json"

    database = Database(database_path)

    with pytest.raises(InvalidKeyError):
        database.exists("   ")

    with pytest.raises(InvalidKeyError):
        database.exists(123)
