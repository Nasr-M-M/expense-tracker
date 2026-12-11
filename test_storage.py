import os

import storage
from models import Expense

storage.DB_NAME = "test_expenses.db"


def test_add_and_get():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 60.0, "category": "food", "description": "lunch", "date": "2026-09-28"}
    )
    result = storage.get_all_expenses_db()

    assert len(result) == 1
    assert result[0]["category"] == "food"

    os.remove("test_expenses.db")




def test_delete():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 10.0, "category": "food", "description": "a", "date": "2026-09-28"}
    )
    storage.add_expense_db(
        {"amount": 20.0, "category": "game", "description": "b", "date": "2026-09-28"}
    )

    first = storage.get_all_expenses_db()[0]
    storage.delete_expense_db(first["id"])
    result = storage.get_all_expenses_db()

    assert len(result) == 1
    assert result[0]["category"] == "game"

    os.remove("test_expenses.db")

def test_update():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 10.0, "category": "food", "description": "a", "date": "2026-09-28"}
    )

    item = storage.get_all_expenses_db()[0]
    storage.update_expense_db(item["id"], "amount", 99.0)
    result = storage.get_all_expenses_db()

    assert result[0]["amount"] == 99.0
    assert result[0]["category"] == "food"

    os.remove("test_expenses.db")


def test_update_invalid_field():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 10.0, "category": "food", "description": "a", "date": "2026-09-28"}
    )

    try:
        storage.update_expense_db(1, "amount; DROP TABLE expenses", 5)
    except ValueError:
        return
    assert False, "Expected ValueError"


def test_find_by_category():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 10.0, "category": "food", "description": "a", "date": "2026-09-28"}
    )
    storage.add_expense_db(
        {"amount": 20.0, "category": "game", "description": "b", "date": "2026-09-28"}
    )
    storage.add_expense_db(
        {"amount": 30.0, "category": "food", "description": "c", "date": "2026-09-28"}
    )

    result = storage.find_by_category_db("food")
    assert len(result) == 2

    result = storage.find_by_category_db("  FOOD ")
    assert len(result) == 2

    result = storage.find_by_category_db("xyz")
    assert result == []

    os.remove("test_expenses.db")


def test_update_full():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 10.0, "category": "food", "description": "a", "date": "2026-09-28"}
    )

    item = storage.get_all_expenses_db()[0]
    storage.update_expense_full_db(
        item["id"],
        {"amount": 99.0, "category": "game", "description": "b", "date": "2026-10-01"},
    )
    result = storage.get_all_expenses_db()

    assert len(result) == 1
    assert result[0]["amount"] == 99.0
    assert result[0]["category"] == "game"
    assert result[0]["description"] == "b"
    assert result[0]["date"] == "2026-10-01"

    os.remove("test_expenses.db")

def test_get_expense():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 10.0, "category": "food", "description": "a", "date": "2026-09-28"}
    )
    storage.add_expense_db(
        {"amount": 20.0, "category": "game", "description": "b", "date": "2026-09-28"}
    )

    first = storage.get_all_expenses_db()[0]
    result = storage.get_expense_db(first["id"])

    assert result["category"] == "food"

    assert storage.get_expense_db(9999) is None

    os.remove("test_expenses.db")

def test_get_all_expense_objects():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 10.0, "category": "food", "description": "a", "date": "2026-09-28"}
    )

    result = storage.get_all_expense_objects()

    assert len(result) == 1
    assert isinstance(result[0], Expense)
    assert result[0].category == "food"
    assert result[0].id is not None

    os.remove("test_expenses.db")


def test_find_by_category_objects():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 10.0, "category": "food", "description": "a", "date": "2026-09-28"}
    )
    storage.add_expense_db(
        {"amount": 20.0, "category": "game", "description": "playstation", "date": "2026-09-28"}
    )

    result = storage.find_by_category_objects("  FOOD ")

    assert len(result) == 1
    assert isinstance(result[0], Expense)
    assert result[0].category == "food"

    os.remove("test_expenses.db")

def test_get_all_expense_objects_sorted():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 10.0, "category": "food", "description": "a", "date": "2026-10-01"}
    )
    storage.add_expense_db(
        {"amount": 20.0, "category": "game", "description": "playstation", "date": "2026-12-01"}
    )
    storage.add_expense_db(
         {"amount": 20.0, "category": "game", "description": "playstation", "date": "2025-11-01"}
    )

    result = storage.get_all_expense_objects()

    dates = [e.date for e in result]

    assert dates == sorted(dates, reverse=True)
    assert result[0].date == "2026-12-01"
    assert result[1].date == "2026-10-01"
    assert result[2].date == "2025-11-01"

    os.remove("test_expenses.db")

def test_get_totals_by_category():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 10.0, "category": "food", "description": "a", "date": "2026-09-28"}
    )
    storage.add_expense_db(
        {"amount": 5.0, "category": "  FOOD ", "description": "b", "date": "2026-09-28"}
    )
    storage.add_expense_db(
        {"amount": 20.0, "category": "game", "description": "c", "date": "2026-09-28"}
    )

    result = storage.get_totals_by_category()

    assert result == [("game", 20.0), ("food", 15.0)]

    os.remove("test_expenses.db")

def test_find_by_month_objects():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 10.0, "category": "food", "description": "a", "date": "2026-10-28"}
    )
    storage.add_expense_db(
        {"amount": 5.0, "category": "  FOOD ", "description": "b", "date": "2026-10-15"}
    )
    storage.add_expense_db(
        {"amount": 20.0, "category": "game", "description": "c", "date": "2026-11-01"}
    )

    result = storage.find_by_month_objects("2026-10")

    assert [e.date for e in result] == ["2026-10-28", "2026-10-15"]
    assert all(isinstance(e, Expense) for e in result)
    assert storage.find_by_month_objects("2025-01") == []

    os.remove("test_expenses.db")

def test_search_expenses():
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")

    storage.init_db()
    storage.add_expense_db(
        {"amount": 10.0, "category": "food", "description": "a", "date": "2026-10-05"}
    )
    storage.add_expense_db(
        {"amount": 20.0, "category": "food", "description": "b", "date": "2026-11-05"}
    )
    storage.add_expense_db(
        {"amount": 30.0, "category": "game", "description": "c", "date": "2026-10-20"}
    )
    storage.add_expense_db(
        {"amount": 40.0, "category": "game", "description": "d", "date": "2026-11-20"}
    )

    result = storage.search_expenses()
    assert [e.date for e in result] == ["2026-11-20", "2026-11-05", "2026-10-20", "2026-10-05"]

    result = storage.search_expenses(category="food")
    assert [e.date for e in result] == ["2026-11-05", "2026-10-05"]

    result = storage.search_expenses(month="2026-10")
    assert [e.date for e in result] == ["2026-10-20", "2026-10-05"]

    result = storage.search_expenses(category="game", month="2026-11")
    assert [e.date for e in result] == ["2026-11-20"]

    result = storage.search_expenses(category="food", month="2025-01")
    assert result == []
    
    os.remove("test_expenses.db")