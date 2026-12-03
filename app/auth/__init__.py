
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from email_validator import validate_email, EmailNotValidError
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from urllib.parse import urljoin, urlparse

from app.extensions import db
from app.models import User


auth = Blueprint("auth", __name__)


def is_safe_url(target):

    if not target:
        return False

    ref_url = urlparse(request.host_url)
    test_url = urlparse(urljoin(request.host_url, target))

    return (
        test_url.scheme in ("http", "https")
        and ref_url.netloc == test_url.netloc
    )


@auth.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("transactions.dashboard"))

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or not password:
            flash("Please fill in all fields.", "error")
            return redirect(url_for("auth.register"))

        if len(name) > 100:
            flash("Name must be under 100 characters.", "error")
            return redirect(url_for("auth.register"))

        try:
            validated_email = validate_email(
                email,
                check_deliverability=False
            )
            email = validated_email.normalized.lower()

        except EmailNotValidError:
            flash("Please enter a valid email address.", "error")
            return redirect(url_for("auth.register"))

        if len(email) > 120:
            flash("Email address is too long.", "error")
            return redirect(url_for("auth.register"))

        if len(password) < 8:
            flash("Password must be at least 8 characters.", "error")
            return redirect(url_for("auth.register"))

        try:
            existing_user = db.session.execute(
                select(User).where(User.email == email)
            ).scalar_one_or_none()

            if existing_user:
                flash("An account with this email already exists.", "error")
                return redirect(url_for("auth.register"))

            new_user = User(
                name=name,
                email=email,
                password_hash=generate_password_hash(password)
            )

            db.session.add(new_user)
            db.session.commit()

        except SQLAlchemyError:
            db.session.rollback()
            flash("Something went wrong. Please try again.", "error")
            return redirect(url_for("auth.register"))

        flash("Account created successfully! Please log in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("transactions.dashboard"))

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        try:
            user = db.session.execute(
                select(User).where(User.email == email)
            ).scalar_one_or_none()

        except SQLAlchemyError:
            db.session.rollback()
            flash("Unable to log in right now. Please try again.", "error")
            return redirect(url_for("auth.login"))

        if user and check_password_hash(user.password_hash, password):

            login_user(user)
            flash("Welcome back!", "success")

            next_page = request.args.get("next")

            if next_page and is_safe_url(next_page):
                return redirect(next_page)

            return redirect(url_for("transactions.dashboard"))

        flash("Invalid email or password.", "error")

    return render_template("login.html")


@auth.route("/logout", methods=["POST"])
@login_required
def logout():

    logout_user()

    flash("You have been logged out.", "success")

    return redirect(url_for("home"))
