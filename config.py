import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-this-key")

    DEBUG = os.getenv("FLASK_DEBUG", "false").lower() == "true"

    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB upload limit