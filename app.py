from functools import wraps

from flask import Flask, abort, redirect, render_template, request, session

from expenses import CURRENCY, validate_amount, validate_date, validate_text
from storage import (
    add_expense_db,
    create_user,
    delete_expense_db,
    get_expense_db,
    get_totals_by_category,
    init_db,
    search_expenses,
    update_expense_full_db,
    verify_user,
)

app = Flask(__name__)
app.secret_key = "change-me-later"


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect("/login")
        return view(*args, **kwargs)

    return wrapped


@app.route("/")
@login_required
def home():
    return redirect("/expenses")


@app.route("/expenses")
@login_required
def expenses_page():
    category = request.args.get("category", "").strip()
    month = request.args.get("month", "").strip()

    expenses = search_expenses(category=category, month=month)
    total = sum(item.amount for item in expenses)
    totals = get_totals_by_category()
    return render_template(
        "expenses.html",
        expenses=expenses,
        currency=CURRENCY,
        total=total,
        category=category,
        month=month,
        totals=totals,
    )


@app.route("/add", methods=["POST"])
@login_required
def add_page():

    try:
        amount = validate_amount(request.form["amount"])
        category = validate_text(request.form["category"])
        description = validate_text(request.form["description"])
        date = validate_date(request.form["date"])
    except ValueError as error:
        return f"Invalid input: {error}", 400

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": date,
    }
    add_expense_db(expense)

    return redirect("/expenses")


@app.route("/delete/<int:expense_id>", methods=["POST"])
@login_required
def delete_page(expense_id):
    delete_expense_db(expense_id)
    return redirect("/expenses")


@app.route("/edit/<int:expense_id>", methods=["GET", "POST"])
@login_required
def edit_page(expense_id):
    expense = get_expense_db(expense_id)
    if expense is None:
        abort(404)

    if request.method == "POST":
        try:
            amount = validate_amount(request.form["amount"])
            category = validate_text(request.form["category"])
            description = validate_text(request.form["description"])
            date = validate_date(request.form["date"])
        except ValueError as error:
            return f"Invalid input: {error}", 400

        update_expense_full_db(
            expense_id,
            {
                "amount": amount,
                "category": category,
                "description": description,
                "date": date,
            },
        )
        return redirect("/expenses")

    return render_template("edit.html", expense=expense)


@app.route("/register", methods=["GET", "POST"])
def register_page():
    if request.method == "POST":
        try:
            username = validate_text(request.form["username"])
            password = validate_text(request.form["password"])
            create_user(username, password)
        except ValueError as error:
            return f"Invalid input: {error}", 400
        return redirect("/login")
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login_page():
    if request.method == "POST":
        user_id = verify_user(request.form["username"], request.form["password"])
        if user_id is None:
            return "Wrong username or password.", 401
        session["user_id"] = user_id
        return redirect("/expenses")
    return render_template("login.html")


@app.route("/logout", methods=["POST"])
def logout_page():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
