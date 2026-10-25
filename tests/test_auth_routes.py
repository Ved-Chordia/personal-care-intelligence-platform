import uuid

def test_register_endpoint(client):
    email = f"route-test-{uuid.uuid4().hex}@example.com"

    response = client.post(
        "/api/auth/register",
        json={
            "name": "Route Test User",
            "email": email,
            "password": "SecureTestPass123!",
        },
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["message"] == "Account created successfully."
    assert data["user"]["name"] == "Route Test User"
    assert data["user"]["email"] == email

def test_login_endpoint(client):
    email = f"login-route-{uuid.uuid4().hex}@example.com"
    # Register a user first so the test is self-contained.
    register_response = client.post(
        "/api/auth/register",
        json={
            "name": "Login Route Test",
            "email": email,
            "password": "SecureTestPass123!",
        },
    )

    assert register_response.status_code == 201

    response = client.post(
        "/api/auth/login",
        json={
            "email": "login-route-20261020@example.com",
            "password": "SecureTestPass123!",
        },
    )

    assert response.status_code == 200

    data = response.get_json()
    assert data["message"] == "Login successful."
    assert data["user"]["email"] == "login-route-20261020@example.com"
    assert "password_hash" not in data["user"]


def test_logout_endpoint_clears_session(client):
    with client.session_transaction() as session:
        session["user_id"] = 123

    response = client.post("/api/auth/logout")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Logout successful."

    with client.session_transaction() as session:
        assert "user_id" not in session


def test_me_requires_authentication(client):
    response = client.get("/api/auth/me")

    assert response.status_code == 401
    assert response.get_json()["error"] == "Authentication required."


def test_me_returns_logged_in_user(client):
    email = f"current-user-{uuid.uuid4().hex}@example.com"
    register_response = client.post(
        "/api/auth/register",
        json={
            "name": "Current User Test",
            "email": email,
            "password": "SecureTestPass123!",
        },
    )

    assert register_response.status_code == 201

    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "current-user-20261020@example.com",
            "password": "SecureTestPass123!",
        },
    )

    assert login_response.status_code == 200

    response = client.get("/api/auth/me")

    assert response.status_code == 200

    data = response.get_json()
    assert data["user"]["name"] == "Current User Test"
    assert data["user"]["email"] == "current-user-20261020@example.com"
    assert "password_hash" not in data["user"]
