
from datetime import date
from decimal import Decimal, InvalidOperation

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_login import login_required, current_user
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db
from app.models import Transaction


transactions = Blueprint("transactions", __name__)


CATEGORIES = [
    "Food",
    "Transport",
    "Shopping",
    "Education",
    "Entertainment",
    "Health",
    "Bills",
    "Salary",
    "Other"
]


@transactions.route("/dashboard")
@login_required
def dashboard():

    user_transactions = db.session.execute(
        select(Transaction)
        .where(Transaction.user_id == current_user.id)
        .order_by(Transaction.date.desc(), Transaction.created_at.desc())
    ).scalars().all()

    income = sum(
        (
            transaction.amount
            for transaction in user_transactions
            if transaction.type == "income"
        ),
        Decimal("0.00")
    )

    expenses = sum(
        (
            transaction.amount
            for transaction in user_transactions
            if transaction.type == "expense"
        ),
        Decimal("0.00")
    )

    balance = income - expenses

    return render_template(
        "dashboard.html",
        user_transactions=user_transactions,
        income=income,
        expenses=expenses,
        balance=balance,
        categories=CATEGORIES
    )


@transactions.route("/add", methods=["POST"])
@login_required
def add_transaction():

    title = request.form.get("title", "").strip()
    amount_input = request.form.get("amount", "").strip()
    category = request.form.get("category", "")
    transaction_type = request.form.get("type", "")
    date_input = request.form.get("date", "")

    if not title or not amount_input or not category or not transaction_type or not date_input:
        flash("Please complete all transaction fields.", "error")
        return redirect(url_for("transactions.dashboard"))

    if len(title) > 150:
        flash("Transaction name must be under 150 characters.", "error")
        return redirect(url_for("transactions.dashboard"))

    if category not in CATEGORIES:
        flash("Please select a valid category.", "error")
        return redirect(url_for("transactions.dashboard"))

    if transaction_type not in ("income", "expense"):
        flash("Please select a valid transaction type.", "error")
        return redirect(url_for("transactions.dashboard"))

    try:
        amount = Decimal(amount_input)

        if not amount.is_finite() or amount <= 0:
            raise InvalidOperation

        if amount.as_tuple().exponent < -2:
            raise InvalidOperation

        transaction_date = date.fromisoformat(date_input)

    except (InvalidOperation, ValueError):
        flash("Please enter a valid amount and date.", "error")
        return redirect(url_for("transactions.dashboard"))

    new_transaction = Transaction(
        user_id=current_user.id,
        title=title,
        amount=amount,
        category=category,
        type=transaction_type,
        date=transaction_date
    )

    try:
        db.session.add(new_transaction)
        db.session.commit()

        flash("Transaction added successfully!", "success")

    except SQLAlchemyError:
        db.session.rollback()
        flash("Could not save your transaction. Please try again.", "error")

    return redirect(url_for("transactions.dashboard"))


@transactions.route("/delete/<int:transaction_id>", methods=["POST"])
@login_required
def delete_transaction(transaction_id):

    transaction = db.session.execute(
        select(Transaction).where(
            Transaction.id == transaction_id,
            Transaction.user_id == current_user.id
        )
    ).scalar_one_or_none()

    if transaction is None:
        flash("Transaction not found.", "error")
        return redirect(url_for("transactions.dashboard"))

    try:
        db.session.delete(transaction)
        db.session.commit()
        flash("Transaction deleted successfully.", "success")

    except SQLAlchemyError:
        db.session.rollback()
        flash("Could not delete the transaction.", "error")

    return redirect(url_for("transactions.dashboard"))
