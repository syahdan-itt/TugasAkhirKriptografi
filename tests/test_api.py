import bcrypt
from sqlalchemy import inspect
from sqlalchemy.engine import Engine
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from src.Entities.User import User


def test_api_and_database_fixtures_are_ready(
    client: TestClient, isolated_engine: Engine
) -> None:
    response = client.get("/openapi.json")

    assert response.status_code == 200
    assert "/transactions/prepare" in response.json()["paths"]
    assert {"transaction", "user", "used_transaction_jti"} <= set(
        inspect(isolated_engine).get_table_names()
    )


def test_register_hashes_password_and_excludes_credentials(
    client: TestClient, isolated_engine: Engine
) -> None:
    password = "synthetic-password-008"
    response = client.post(
        "/auth/register",
        json={"username": "synthetic-user", "password": password},
    )

    assert response.status_code == 201
    assert response.json() == {
        "id": 1,
        "username": "synthetic-user",
        "role": "user",
    }
    assert password not in response.text
    with Session(isolated_engine) as session:
        user = session.exec(
            select(User).where(User.username == "synthetic-user")
        ).one()
    assert user.password_hash != password
    assert bcrypt.checkpw(password.encode(), user.password_hash.encode())


def test_register_rejects_duplicate_username(client: TestClient) -> None:
    payload = {"username": "synthetic-user", "password": "synthetic-password"}

    first_response = client.post("/auth/register", json=payload)
    duplicate_response = client.post("/auth/register", json=payload)

    assert first_response.status_code == 201
    assert duplicate_response.status_code == 409
    assert "password" not in duplicate_response.text.lower()


def test_login_returns_access_token_and_me_hides_credentials(
    client: TestClient,
) -> None:
    password = "synthetic-password-008"
    client.post(
        "/auth/register",
        json={"username": "synthetic-user", "password": password},
    )

    login_response = client.post(
        "/auth/login",
        json={"username": "synthetic-user", "password": password},
    )

    assert login_response.status_code == 200
    token_data = login_response.json()
    assert token_data["token_type"] == "bearer"
    assert "password" not in token_data
    profile_response = client.get(
        "/me",
        headers={"Authorization": f"Bearer {token_data['access_token']}"},
    )
    assert profile_response.status_code == 200
    assert profile_response.json() == {
        "username": "synthetic-user",
        "role": "user",
    }


def test_login_and_profile_reject_invalid_credentials_or_tokens(
    client: TestClient,
) -> None:
    password = "synthetic-password-008"
    client.post(
        "/auth/register",
        json={"username": "synthetic-user", "password": password},
    )

    bad_login = client.post(
        "/auth/login",
        json={"username": "synthetic-user", "password": "incorrect-password"},
    )
    no_token = client.get("/me")
    invalid_token = client.get(
        "/me", headers={"Authorization": "Bearer not-a-jwt"}
    )

    assert bad_login.status_code == 401
    assert "access_token" not in bad_login.json()
    assert no_token.status_code == 401
    assert invalid_token.status_code == 401
