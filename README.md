# Key-Value Database

A lightweight, persistent key-value database built with Python. It stores data in JSON format and provides basic database operations with input validation, custom exceptions, atomic file saving, logging, and automated tests.

## Features

- Store and retrieve key-value pairs.
- Delete existing records.
- Check whether a key exists.
- Retrieve all records.
- JSON-based persistent storage.
- Validate keys and JSON-compatible values.
- Custom exception handling.
- Atomic file replacement when saving data.
- Logging to both console and file.
- Automated testing with pytest.
- Deep copying to protect internal database data.

## Project Structure

```text
key-value-database/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   └── logging_config.py
│
├── database/
│   ├── __init__.py
│   ├── engine.py
│   ├── storage.py
│   └── exceptions.py
│
├── data/
├── logs/
│
├── tests/
│   └── test_database.py
│
├── main.py
├── requirements.txt
└── .gitignore
```

## Technologies Used

- Python
- JSON
- pathlib
- Logging
- pytest

## Installation

Clone the repository:

```bash
git clone https://github.com/adityanathpatil1996/key-value-database.git
cd key-value-database
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

The database is stored in:

```text
data/database.json
```

The application creates the database file automatically if it does not exist.

## Database Operations

The `Database` class provides the following methods:

| Method | Description |
|---|---|
| `set(key, value)` | Stores a value under a key. |
| `get(key)` | Retrieves a value using its key. |
| `delete(key)` | Deletes an existing key. |
| `exists(key)` | Checks whether a key exists. |
| `get_all()` | Returns a deep copy of all records. |

## Logging

Application logs are written to:

```text
logs/database.log
```

Logging includes successful operations, warnings, and errors.

## Running Tests

Run the automated test suite:

```bash
python -m pytest -v
```

Tests cover database operations, validation, persistence, data integrity, and corrupted database files.

## Future Improvements

- Write-ahead logging (WAL) and crash recovery.
- Improved concurrent access handling.
- Cloud-based storage integration.
- Docker containerization.
- Continuous integration with GitHub Actions.

## License

This project is available under the MIT License.