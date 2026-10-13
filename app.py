from flask import Flask, jsonify

from config import Config
from extensions import db, migrate

import models  # Registers database models for Flask-Migrate

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize database and migration extensions
    db.init_app(app)
    migrate.init_app(app, db)

    @app.route("/")
    def home():
        return jsonify({
            "message": "Personal Care Intelligence Platform",
            "status": "running"
        })

    @app.route("/health")
    def health():
        return jsonify({
            "status": "healthy"
        }), 200

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        debug=app.config["DEBUG"]
    )