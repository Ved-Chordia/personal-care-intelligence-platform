from flask import Flask, jsonify
from flask_wtf.csrf import CSRFProtect
from config import Config
from extensions import db, migrate

import models  # Registers database models for Flask-Migrate

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    from routes.auth_routes import auth_bp
    from routes.assessment_routes import assessment_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(assessment_bp)
    
    csrf = CSRFProtect()
    csrf.init_app(app)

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