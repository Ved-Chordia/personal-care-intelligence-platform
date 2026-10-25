from flask import Blueprint, jsonify, request, session
from models.user import User
from extensions import db

from services.auth_service import (
    AuthenticationError,
    authenticate_user,
    register_user,
    
)

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON request body is required."}), 400

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    try:
        user = register_user(name, email, password)
        db.session.commit()

        return jsonify({
            "message": "Account created successfully.",
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
            },
        }), 201

    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    except AuthenticationError as error:
        return jsonify({"error": str(error)}), 409


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON request body is required."}), 400

    email = data.get("email")
    password = data.get("password")

    try:
        user = authenticate_user(email, password)

        session.clear()
        session["user_id"] = user.id

        return jsonify({
            "message": "Login successful.",
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
            },
        }), 200

    except ValueError:
        return jsonify({"error": "Invalid email or password."}), 401

    except AuthenticationError:
        return jsonify({"error": "Invalid email or password."}), 401


@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()

    return jsonify({
        "message": "Logout successful."
    }), 200


@auth_bp.route("/me", methods=["GET"])
def current_user():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"error": "Authentication required."}), 401

    user = db.session.get(User, user_id)

    if user is None or not user.is_active:
        session.clear()
        return jsonify({"error": "Authentication required."}), 401

    return jsonify({
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email,
        }
    }), 200
