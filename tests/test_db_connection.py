from dotenv import load_dotenv
from sqlalchemy import create_engine, text
import os

load_dotenv()

database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise RuntimeError(
        "DATABASE_URL not found. Check your .env file."
    )

engine = create_engine(
    database_url,
    pool_pre_ping=True,
    connect_args={"connect_timeout": 5},
)

try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT DATABASE(), VERSION()")
        )
        database_name, mysql_version = result.fetchone()

        print("Database connection successful!")
        print(f"Database: {database_name}")
        print(f"MySQL version: {mysql_version}")

except Exception as error:
    print("Database connection failed.")
    print(f"Error type: {type(error).__name__}")
    print(f"Error details: {error}")
finally:
    engine.dispose()