from flask_wtf.csrf import CSRFProtect
from flask import Flask, jsonify, render_template, session, redirect, url_for, request
from config import Config
from extensions import db, migrate

import models  # Registers database models for Flask-Migrate


def create_app(config_class=Config):
    app = Flask(
        __name__,
        template_folder="frontend/templates",
        static_folder="frontend/static"
    )

    app.config.from_object(config_class)

    # Register API blueprints
    from routes.auth_routes import auth_bp
    from routes.assessment_routes import assessment_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(assessment_bp)

    # Initialize security and database extensions
    csrf = CSRFProtect()
    csrf.init_app(app)

    db.init_app(app)
    migrate.init_app(app, db)

    # Frontend homepage
    @app.route("/")
    def home():
        return render_template("index.html")

    # Login-protected assessment page
    
    @app.route("/assessment")
    def assessment_page():
        domain = request.args.get("domain", "skin").lower()

        if domain not in ["skin", "hair", "scalp"]:
            domain = "skin"

        return render_template("assessment.html", domain=domain)


    # Dashboard
    @app.route("/dashboard")
    def dashboard_page():
        if "user_id" not in session:
            return redirect(url_for("login_page"))

        return render_template("dashboard.html")


    # Login page
    @app.route("/login")
    def login_page():
        return render_template("login.html")

    # API status endpoint
    @app.route("/api/status")
    def api_status():
        return jsonify({
            "message": "Personal Care Intelligence Platform",
            "status": "running"
        })

    # Health endpoint
    @app.route("/health")
    def health():
        return jsonify({
            "status": "healthy"
        }), 200

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])
