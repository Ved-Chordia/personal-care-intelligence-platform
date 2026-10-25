import pytest
from sqlalchemy import inspect

from app import create_app
from config import TestConfig
from extensions import db


@pytest.fixture(scope="session")
def app():
    application = create_app(TestConfig)

    with application.app_context():
        database_name = db.engine.url.database

        if database_name != "personal_care_test_db":
            raise RuntimeError(
                f"Unsafe test database: {database_name}"
            )

        if not inspect(db.engine).has_table("alembic_version"):
            raise RuntimeError(
                "Test database migrations have not been initialized."
            )

        yield application

        db.session.remove()
        db.engine.dispose()



@pytest.fixture
def db_session(app):
    with app.app_context():
        db.session.remove()

        connection = db.engine.connect()
        transaction = connection.begin()

        db.session.configure(
            bind=connection,
            join_transaction_mode="create_savepoint",
        )

        try:
            yield db.session
        finally:
            db.session.remove()
            transaction.rollback()
            connection.close()


@pytest.fixture
def client(app, db_session):
    with app.test_client() as test_client:
        yield test_client