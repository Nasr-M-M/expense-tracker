from config import CURRENCY
from models import Expense


def test_round_trip():
    data = {
        "amount": 40.0,
        "category": "game",
        "description": "diablo",
        "date": "2026-09-25",
    }
    expense = Expense.from_dict(data)
    assert expense.to_dict() == data


def test_format():
    expense = Expense(40.0, "game", "diablo", "2026-09-25")

    result = expense.format()

    assert result == f"game - diablo - 40.00 {CURRENCY} - 2026-09-25"


def test_from_dict_keeps_id():
    data = {
        "id": 7,
        "amount": 40.0,
        "category": "game",
        "description": "diablo",
        "date": "2026-09-25",
    }
    expense = Expense.from_dict(data)
    assert expense.id == 7
