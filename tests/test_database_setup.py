import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from sqlalchemy import inspect
from flask_migrate import upgrade
from app import create_app
from config import TestConfig
from extensions import db
import models


def setup_test_database():
    app = create_app(TestConfig)

    with app.app_context():
        database_name = db.engine.url.database

        if database_name != "personal_care_test_db":
            raise RuntimeError(
                f"Unsafe database target: {database_name}"
            )

        inspector = inspect(db.engine)
        existing_tables = set(inspector.get_table_names())

        # Refuse to migrate a database containing manually created tables
        # but no Alembic history.
        if existing_tables and "alembic_version" not in existing_tables:
            raise RuntimeError(
                "The test database contains tables without migration "
                "history. Clean it up before running migrations."
            )

        upgrade(directory=str(PROJECT_ROOT / "migrations"))

        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        revision = db.session.execute(
            db.text("SELECT version_num FROM alembic_version")
        ).scalar()

        print("Test database:", database_name)
        print("Migration revision:", revision)
        print("Tables:", tables)


if __name__ == "__main__":
    setup_test_database()