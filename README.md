Student Dorm Shared Expense Splitting System
A system for managing dorm residents, recording shared bills, and splitting costs among members.
Folder Structure
database/schema.sql: Database schema for Users, Items, Invoices, and Invoice_Items.
src/db_connection.py: SQLite connection and table initialization.
src/models_logic.py: CRUD operations and expense split calculation.
src/main.py: Command-line interface for running the system.
tests/test_models_logic.py: Unit tests for core logic functions.
Setup and Running
Run python src/main.py to start the CLI app and initialize the database.
Run pytest from the project root to execute tests.
