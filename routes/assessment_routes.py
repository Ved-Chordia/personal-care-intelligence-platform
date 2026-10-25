
from flask import Blueprint, jsonify, request, session
from sqlalchemy.exc import SQLAlchemyError

from extensions import db
from models.assessment import Assessment
from models.assessment_concern import AssessmentConcern
from models.user import User

from services.recommendation_service import (
    AssessmentNotFoundError,
    get_recommendations,
)

assessment_bp = Blueprint("assessment", __name__, url_prefix="/api")


@assessment_bp.route("/assessments", methods=["POST"])
def create_assessment():
    # Require a logged-in user.
    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Authentication required."}), 401

    user = db.session.get(User, user_id)

    if user is None or not user.is_active:
        session.clear()
        return jsonify({"error": "Authentication required."}), 401

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON object is required."}), 400

    domain = data.get("domain")
    answers = data.get("answers")
    concerns = data.get("concerns", [])
    summary = data.get("summary")

    if domain not in {"skin", "hair", "scalp"}:
        return jsonify({
            "error": "Domain must be skin, hair, or scalp."
        }), 400

    if not isinstance(answers, dict):
        return jsonify({
            "error": "Answers must be a JSON object."
        }), 400

    if not isinstance(concerns, list):
        return jsonify({
            "error": "Concerns must be a list."
        }), 400

    if summary is not None and not isinstance(summary, str):
        return jsonify({
            "error": "Summary must be a string."
        }), 400

    # Validate concern entries before writing anything to the database.
    validated_concerns = []

    for concern in concerns:
        if not isinstance(concern, dict):
            return jsonify({
                "error": "Each concern must be an object."
            }), 400

        code = concern.get("code")
        severity = concern.get("severity")

        if (
            not isinstance(code, str)
            or not code.strip()
            or len(code.strip()) > 60
        ):
            return jsonify({
                "error": "Each concern needs a code of 1–60 characters."
            }), 400

        if severity is not None and (
            not isinstance(severity, str)
            or len(severity) > 20
        ):
            return jsonify({
                "error": "Concern severity must be a string of at most 20 characters."
            }), 400

        validated_concerns.append({
            "code": code.strip().lower(),
            "severity": severity,
        })

    assessment = Assessment(
        user_id=user.id,
        domain=domain,
        answers_json=answers,
        summary=summary,
    )

    try:
        db.session.add(assessment)
        db.session.flush()

        for concern in validated_concerns:
            db.session.add(
                AssessmentConcern(
                    assessment_id=assessment.id,
                    domain=domain,
                    concern_code=concern["code"],
                    severity=concern["severity"],
                )
            )

        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({
            "error": "Could not save the assessment."
        }), 500

    return jsonify({
        "message": "Assessment saved successfully.",
        "assessment": {
            "id": assessment.id,
            "domain": assessment.domain,
            "answers": assessment.answers_json,
            "summary": assessment.summary,
            "concerns": [
                {
                    "code": concern["code"],
                    "severity": concern["severity"],
                }
                for concern in validated_concerns
            ],
        },
    }), 201


@assessment_bp.route("/recommendations/<domain>", methods=["GET"])
def get_user_recommendations(domain):
    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Authentication required."}), 401

    user = db.session.get(User, user_id)

    if user is None or not user.is_active:
        session.clear()
        return jsonify({"error": "Authentication required."}), 401

    if domain not in {"skin", "hair", "scalp"}:
        return jsonify({
            "error": "Domain must be skin, hair, or scalp."
        }), 400

    try:
        products = get_recommendations(user.id, domain)

    except AssessmentNotFoundError:
        return jsonify({
            "error": f"No {domain} assessment was found for this user."
        }), 404

    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    return jsonify({
        "domain": domain,
        "count": len(products),
        "recommendations": [
            {
                "id": product.id,
                "name": product.name,
                "brand": product.brand,
                "category": product.category,
                "description": product.description,
                "price_amount": (
                    str(product.price_amount)
                    if product.price_amount is not None
                    else None
                ),
                "price_currency": product.price_currency,
                "product_url": product.product_url,
                "marketplace": product.marketplace,
                "availability_status": product.availability_status,
                "last_verified_at": (
                    product.last_verified_at.isoformat()
                    if product.last_verified_at
                    else None
                ),
            }
            for product in products
        ],
    }), 200
