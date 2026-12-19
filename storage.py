import sqlite3
from werkzeug.security import check_password_hash, generate_password_hash
from models import Expense

DB_NAME = "expenses.db"
ALLOWED_FIELDS = {"amount", "category", "description", "date"}


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def add_expense_db(expense):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO expenses (amount, category, description, date) VALUES (?, ?, ?, ?)",
        (
            expense["amount"],
            expense["category"],
            expense["description"],
            expense["date"],
        ),
    )
    conn.commit()
    conn.close()


def get_all_expenses_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, amount, category, description, date FROM expenses")
    rows = cursor.fetchall()
    conn.close()

    expenses = []
    for row in rows:
        expenses.append(
            {
                "id": row[0],
                "amount": row[1],
                "category": row[2],
                "description": row[3],
                "date": row[4],
            }
        )
    return expenses


def get_totals_by_category():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT LOWER(TRIM(category)), SUM(amount) FROM expenses "
        "GROUP BY LOWER(TRIM(category)) ORDER BY SUM(amount) DESC"
    )
    rows = cursor.fetchall()
    conn.close()

    return [(category, total) for category, total in rows]


def get_expense_db(expense_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, amount, category, description, date FROM expenses WHERE id = ?",
        (expense_id,),
    )
    row = cursor.fetchone()
    conn.close()

    if row is None:
        return None

    return {
        "id": row[0],
        "amount": row[1],
        "category": row[2],
        "description": row[3],
        "date": row[4],
    }


def delete_expense_db(expense_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()


def update_expense_db(expense_id, field, new_value):
    if field not in ALLOWED_FIELDS:
        raise ValueError(f"Invalid field: {field}")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        f"UPDATE expenses SET {field} = ? WHERE id = ?",
        (new_value, expense_id),
    )
    conn.commit()
    conn.close()


def update_expense_full_db(expense_id, expense):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE expenses SET amount = ?, category = ?, description = ?, date = ? "
        "WHERE id = ?",
        (
            expense["amount"],
            expense["category"],
            expense["description"],
            expense["date"],
            expense_id,
        ),
    )
    conn.commit()
    conn.close()


def find_by_category_db(category):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, amount, category, description, date FROM expenses "
        "WHERE LOWER(TRIM(category)) = LOWER(TRIM(?))",
        (category,),
    )
    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "id": r[0],
            "amount": r[1],
            "category": r[2],
            "description": r[3],
            "date": r[4],
        }
        for r in rows
    ]


def search_expenses(category=None, month=None):
    query = "SELECT id, amount, category, description, date FROM expenses"
    conditions = []
    params = []

    if category:
        conditions.append("LOWER(TRIM(category)) = LOWER(TRIM(?))")
        params.append(category)
    if month:
        conditions.append("date LIKE ?")
        params.append(month + "%")

    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    query += " ORDER BY date DESC"

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()

    return [Expense(r[1], r[2], r[3], r[4], r[0]) for r in rows]


def normalize_username(username):
    return username.strip().lower()


def create_user(username, password):
    username = normalize_username(username)
    password_hash = generate_password_hash(password)
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, password_hash),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        raise ValueError("Username already taken.")
    finally:
        conn.close()


def verify_user(username, password):
    username = normalize_username(username)
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, password_hash FROM users WHERE username = ?", (username,)
    )
    row = cursor.fetchone()
    conn.close()

    if row is None:
        return None
    if check_password_hash(row[1], password):
        return row[0]
    return None
