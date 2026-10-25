import uuid
def test_create_assessment_requires_authentication(client):
    response = client.post(
        "/api/assessments",
        json={
            "domain": "skin",
            "answers": {"skin_type": "oily"},
            "concerns": [{"code": "acne", "severity": "moderate"}],
        },
    )

    assert response.status_code == 401
    assert response.get_json()["error"] == "Authentication required."


def test_create_assessment_rejects_invalid_domain(client):
    register_response = client.post(
        "/api/auth/register",
        json={
            "name": "Assessment Test User",
            "email": "invalid-domain-test-20261021-2308@example.com",
            "password": "SecureTestPass123!",
        },
    )
    assert register_response.status_code == 201

    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "invalid-domain-test-20261021-2308@example.com",
            "password": "SecureTestPass123!",
        },
    )
    assert login_response.status_code == 200

    response = client.post(
        "/api/assessments",
        json={
            "domain": "teeth",
            "answers": {},
            "concerns": [],
        },
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == (
        "Domain must be skin, hair, or scalp."
    )
    
def test_create_assessment_successfully(client):
    email = f"successful-assessment-{uuid.uuid4().hex}@example.com"

    register_response = client.post(
        "/api/auth/register",
        json={
            "name": "Successful Assessment User",
            "email": email,
            "password": "SecureTestPass123!",
        },
    )
    assert register_response.status_code == 201

    login_response = client.post(
        "/api/auth/login",
        json={
            "email": email,
            "password": "SecureTestPass123!",
        },
    )
    assert login_response.status_code == 200

    response = client.post(
        "/api/assessments",
        json={
            "domain": "skin",
            "answers": {
                "skin_type": "oily",
                "routine": "basic",
            },
            "concerns": [
                {"code": "acne", "severity": "moderate"},
            ],
            "summary": "Oily skin with acne concerns",
        },
    )

    assert response.status_code == 201

    data = response.get_json()
    assert data["message"] == "Assessment saved successfully."
    assert data["assessment"]["domain"] == "skin"
    assert data["assessment"]["answers"]["skin_type"] == "oily"
    assert data["assessment"]["summary"] == (
        "Oily skin with acne concerns"
    )
    assert data["assessment"]["concerns"][0]["code"] == "acne"
    assert data["assessment"]["concerns"][0]["severity"] == "moderate"


def test_get_recommendations_requires_authentication(client):
    response = client.get("/api/recommendations/skin")

    assert response.status_code == 401
    assert response.get_json()["error"] == "Authentication required."


def test_get_recommendations_rejects_invalid_domain(client):
    register_response = client.post(
        "/api/auth/register",
        json={
            "name": "Invalid Recommendation Domain User",
            "email": f"invalid-recommendation-{uuid.uuid4().hex}@example.com",
            "password": "SecureTestPass123!",
        },
    )
    assert register_response.status_code == 201

    login_response = client.post(
        "/api/auth/login",
        json={
            "email": register_response.get_json()["user"]["email"],
            "password": "SecureTestPass123!",
        },
    )
    assert login_response.status_code == 200

    response = client.get("/api/recommendations/teeth")

    assert response.status_code == 400
    assert response.get_json()["error"] == (
        "Domain must be skin, hair, or scalp."
    )


def test_get_recommendations_without_assessment(client):
    email = f"no-assessment-{uuid.uuid4().hex}@example.com"
    password = "SecureTestPass123!"

    register_response = client.post(
        "/api/auth/register",
        json={
            "name": "No Assessment User",
            "email": email,
            "password": password,
        },
    )
    assert register_response.status_code == 201

    login_response = client.post(
        "/api/auth/login",
        json={
            "email": email,
            "password": password,
        },
    )
    assert login_response.status_code == 200

    response = client.get("/api/recommendations/skin")

    assert response.status_code == 404
    assert response.get_json()["error"] == (
        "No skin assessment was found for this user."
    )
