# Student Dorm Shared Expense Splitting System

A Python command-line application for managing dorm residents, recording shared bills, and calculating an equal expense share per member.

## Structure
```text
database/schema.sql
src/__init__.py
src/db_connection.py
src/models_logic.py
src/main.py
tests/test_models_logic.py
requirements.txt
.gitignore
```

## Requirements
- Python 3.9 or later
- Install test dependency: `python -m pip install -r requirements.txt`

## Run
From the project root:
`python src/main.py`

## Test
From the project root:
`python -m pytest -v`

The tests use a temporary SQLite database and do not change the normal project database.
