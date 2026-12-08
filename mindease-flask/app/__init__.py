import logging
import os
import secrets

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

db = SQLAlchemy()
logger = logging.getLogger(__name__)


def create_app():
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    templates_path = os.path.join(project_root, "templates")
    static_path = os.path.join(project_root, "static")

    app = Flask(
        __name__,
        instance_path=os.path.join(project_root, "instance"),
        instance_relative_config=True,
        template_folder=templates_path,
        static_folder=static_path,
        static_url_path="/static",
    )

    # SQLite is convenient for local development. Vercel's deployment filesystem
    # is read-only, so its temporary database is placed under /tmp unless a
    # persistent DATABASE_URL is configured.
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        if os.getenv("VERCEL") == "1":
            database_url = "sqlite:////tmp/mindease.db"
        else:
            os.makedirs(app.instance_path, exist_ok=True)
            database_url = f"sqlite:///{os.path.join(app.instance_path, 'mindease.db')}"

    # Render and other providers may supply the legacy postgres:// scheme.
    if database_url.startswith("postgres://"):
        database_url = database_url.replace(
            "postgres://", "postgresql+psycopg://", 1
        )
    elif database_url.startswith("postgresql://"):
        database_url = database_url.replace(
            "postgresql://", "postgresql+psycopg://", 1
        )

    secret_key = os.getenv("SECRET_KEY")
    if not secret_key:
        # Do not let a missing optional deployment setting take down every
        # route at cold start. Configure SECRET_KEY in production to keep
        # sessions valid across serverless instances and restarts.
        secret_key = secrets.token_hex(32)
        if os.getenv("VERCEL") == "1":
            logger.warning(
                "SECRET_KEY is not configured; sessions will not persist across "
                "Vercel function instances. Set SECRET_KEY in the project settings."
            )

    # Configuration
    app.config["SECRET_KEY"] = secret_key
    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {"pool_pre_ping": True}
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
    app.config["SESSION_COOKIE_SECURE"] = os.getenv("VERCEL") == "1"

    # Initialize Extensions
    db.init_app(app)
    CORS(app)

    # Register Blueprint
    from .main import main_bp

    app.register_blueprint(main_bp)

    # Create Database Tables
    with app.app_context():
        db.create_all()

    return app
