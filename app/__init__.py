
import os

from flask import Flask, render_template, redirect, url_for
from flask_login import current_user
from dotenv import load_dotenv

from app.extensions import db, login_manager, migrate, csrf


def create_app():

    project_root = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )

    load_dotenv(os.path.join(project_root, ".env"))

    app = Flask(__name__)

    os.makedirs(app.instance_path, exist_ok=True)

    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

    if not app.config["SECRET_KEY"]:
        raise RuntimeError(
            "SECRET_KEY is missing. Check your .env file."
        )

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///pennywise.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page."
    login_manager.login_message_category = "info"

    from app.models import User

    from app.auth import auth
    from app.transactions import transactions

    app.register_blueprint(auth, url_prefix="/auth")
    app.register_blueprint(transactions, url_prefix="/transactions")

    @login_manager.user_loader
    def load_user(user_id):
        try:
            return db.session.get(User, int(user_id))
        except (ValueError, TypeError):
            return None

    @app.route("/")
    def home():
        return render_template("index.html")

    return app
