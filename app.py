from flask import Flask, abort, redirect, render_template, request

from expenses import CURRENCY, validate_amount, validate_date, validate_text
from storage import (
    add_expense_db,
    delete_expense_db,
    find_by_category_objects,
    get_all_expense_objects,
    get_expense_db,
    get_totals_by_category,
    init_db,
    update_expense_full_db,
)

app = Flask(__name__)

@app.route("/")
def home():
    return redirect("/expenses")


@app.route("/expenses")
def expenses_page():
    category = request.args.get("category", "").strip()
    if category:
        expenses = find_by_category_objects(category)
    else:
        expenses = get_all_expense_objects()
    total = sum(item.amount for item in expenses)
    totals = get_totals_by_category()
    return render_template(
        "expenses.html",
        expenses=expenses,
        currency=CURRENCY,
        total=total,
        category=category,
        totals=totals,
    )
    


@app.route("/add", methods=["POST"])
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
def delete_page(expense_id):
    delete_expense_db(expense_id)
    return redirect("/expenses")

@app.route("/edit/<int:expense_id>", methods=["GET", "POST"])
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

if __name__ == "__main__":
    init_db()
    app.run(debug=True)