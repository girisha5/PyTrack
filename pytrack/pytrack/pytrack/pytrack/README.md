# PyTrack

Command-line task tracking and prioritization tool built with Python, OOP, and SQLite.

## Features
- Add, list, prioritize, complete, and delete tasks in the terminal.
- Modular OOP backend separating domain models (`models.py`), persistence (`database.py`), and CLI flow (`cli.py`).
- SQLite CRUD operations with parameterized queries and input validation.

## Run
```bash
python -m pytrack.cli
