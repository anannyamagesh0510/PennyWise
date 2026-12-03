
from datetime import datetime, timezone

from flask_login import UserMixin

from app.extensions import db


class User(UserMixin, db.Model):
    __tablename__ = "users"

    __table_args__ = (
        db.CheckConstraint(
            "length(trim(name)) > 0",
            name="check_user_name"
        ),
        db.CheckConstraint(
            "email = lower(email)",
            name="check_email_lowercase"
        ),
    )

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(256),
        nullable=False
    )

    transactions = db.relationship(
        "Transaction",
        back_populates="user",
        cascade="all, delete-orphan"
    )


class Transaction(db.Model):
    __tablename__ = "transactions"

    __table_args__ = (
        db.CheckConstraint(
            "amount > 0",
            name="check_positive_amount"
        ),
        db.CheckConstraint(
            "type IN ('income', 'expense')",
            name="check_transaction_type"
        ),
        db.CheckConstraint(
            "length(trim(title)) > 0",
            name="check_transaction_title"
        ),
    )

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    title = db.Column(db.String(150), nullable=False)

    amount = db.Column(db.Numeric(12, 2), nullable=False)

    category = db.Column(db.String(50), nullable=False)

    type = db.Column(db.String(10), nullable=False)

    date = db.Column(
        db.Date,
        nullable=False,
        default=lambda: datetime.now(timezone.utc).date()
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    user = db.relationship(
        "User",
        back_populates="transactions"
    )
