# Expense Tracker

![Tests](https://github.com/Nasr-M-M/expense-tracker/actions/workflows/tests.yml/badge.svg)

<img src="screenshots/home.png" alt="Expense Tracker web page" width="700">

A personal expense tracker built with Python. It has a command-line version and a web version (Flask) that share the same SQLite database.

## Features
- Add, view, edit, and delete expenses (command line)
- Add, edit, and delete expenses from the web page
- Search by category and by month, with the total for the results
- Spending totals grouped by category
- Input validation shared by both versions
- Data saved in a SQLite database

## Project structure
- main.py: command-line menu
- app.py: Flask web app
- expenses.py: expense logic and input validation
- models.py: the Expense class
- storage.py: SQLite database functions
- config.py: settings (currency)
- templates/expenses.html: the main page template
- templates/edit.html: the edit page template
- static/style.css: page styling
- test_expenses.py: tests for the logic and validation
- test_models.py: tests for the Expense class
- test_storage.py: tests for the database functions

## How to run the command-line app
```
python main.py
```

## How to run the web app
```
pip install -r requirements.txt
python app.py
```
Then open http://127.0.0.1:5000

## How to run tests
```
pip install -r requirements.txt
python -m pytest
```

## What I learned
- Structuring a Python project into modules (logic, storage, web, config)
- Moving from JSON files to a SQLite database
- Writing tests with pytest, including mocking `input()` and using a temporary database
- Building a Flask web app on top of the same database used by the command-line version
- Validating input on the server side, shared between both interfaces
- Using Git and GitHub with small, focused commits
- Linting and formatting with ruff