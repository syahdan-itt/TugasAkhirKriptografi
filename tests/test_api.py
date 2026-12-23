from datetime import datetime, timedelta, timezone

import bcrypt
from sqlalchemy import event, inspect
from sqlalchemy.engine import Engine
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from index import app as api_app
from src.Entities.Transaction import Transaction
from src.Entities.UsedTransactionJTI import UsedTransactionJTI
from src.Entities.User import User
from src.Requests.TransactionRequest import TransactionRequest
from src.Services.Cryptograph.JWTService import (
    create_transaction_token,
    verify_transaction_token,
)
from src.Services.TransactionService import canonical_transaction_hash


def test_api_and_database_fixtures_are_ready(
    client: TestClient, isolated_engine: Engine
) -> None:
    response = client.get("/openapi.json")
    application_paths = api_app.openapi()["paths"]

    assert response.status_code == 200
    assert "/transactions/prepare" in response.json()["paths"]
    assert {
        "/auth/register",
        "/auth/login",
        "/me",
        "/transactions",
        "/transactions/prepare",
    } <= set(application_paths)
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


def _registered_access_token(client: TestClient) -> str:
    password = "synthetic-password-008"
    client.post(
        "/auth/register",
        json={"username": "synthetic-user", "password": password},
    )
    response = client.post(
        "/auth/login",
        json={"username": "synthetic-user", "password": password},
    )
    assert response.status_code == 200
    return response.json()["access_token"]


def test_prepare_uses_canonical_body_and_unique_short_lived_tokens(
    client: TestClient, isolated_engine: Engine
) -> None:
    authorization = {"Authorization": f"Bearer {_registered_access_token(client)}"}
    first_body = {
        "sender": "synthetic-001",
        "recipient": "synthetic-002",
        "amount": 4500,
    }
    reordered_body = {
        "amount": 4500,
        "recipient": "synthetic-002",
        "sender": "synthetic-001",
    }

    first = client.post(
        "/transactions/prepare", json=first_body, headers=authorization
    )
    second = client.post(
        "/transactions/prepare", json=reordered_body, headers=authorization
    )

    assert first.status_code == second.status_code == 200
    first_token = verify_transaction_token(first.json()["transaction_token"])
    second_token = verify_transaction_token(second.json()["transaction_token"])
    assert first_token["tx_hash"] == second_token["tx_hash"]
    assert first_token["tx_hash"] == canonical_transaction_hash(
        TransactionRequest.model_validate(first_body)
    )
    assert first_token["jti"] != second_token["jti"]
    assert first_token["exp"] - first_token["iat"] == 60
    assert first.json()["expires_in"] == 60
    with Session(isolated_engine) as session:
        assert session.exec(select(Transaction)).all() == []


def test_prepare_requires_access_token(client: TestClient) -> None:
    response = client.post(
        "/transactions/prepare",
        json={
            "sender": "synthetic-001",
            "recipient": "synthetic-002",
            "amount": 4500,
        },
    )

    assert response.status_code == 401


def _prepared_transaction(
    client: TestClient,
) -> tuple[dict[str, object], dict[str, str], str]:
    access_token = _registered_access_token(client)
    body = {
        "sender": "synthetic-001",
        "recipient": "synthetic-002",
        "amount": 4500,
    }
    response = client.post(
        "/transactions/prepare",
        json=body,
        headers={"Authorization": f"Bearer {access_token}"},
    )
    assert response.status_code == 200
    return (
        body,
        {
            "Authorization": f"Bearer {access_token}",
            "X-Transaction-Token": response.json()["transaction_token"],
        },
        response.json()["transaction_token"],
    )


def test_submit_stores_transaction_once_and_rejects_replay(
    client: TestClient, isolated_engine: Engine
) -> None:
    body, headers, _ = _prepared_transaction(client)

    first = client.post("/transactions", json=body, headers=headers)
    replay = client.post("/transactions", json=body, headers=headers)

    assert first.status_code == 201
    assert first.json()["status"] == "success"
    assert replay.status_code == 409
    with Session(isolated_engine) as session:
        assert len(session.exec(select(Transaction)).all()) == 1
        assert len(session.exec(select(UsedTransactionJTI)).all()) == 1


def test_submit_rejects_changed_body_without_partial_writes(
    client: TestClient, isolated_engine: Engine
) -> None:
    body, headers, _ = _prepared_transaction(client)
    body["amount"] = 4501

    response = client.post("/transactions", json=body, headers=headers)

    assert response.status_code == 400
    with Session(isolated_engine) as session:
        assert session.exec(select(Transaction)).all() == []
        assert session.exec(select(UsedTransactionJTI)).all() == []


def test_submit_rejects_expired_transaction_token(
    client: TestClient, isolated_engine: Engine
) -> None:
    access_token = _registered_access_token(client)
    body = {
        "sender": "synthetic-001",
        "recipient": "synthetic-002",
        "amount": 4500,
    }
    transaction_token = create_transaction_token(
        canonical_transaction_hash(TransactionRequest.model_validate(body)),
        now=datetime.now(timezone.utc) - timedelta(seconds=61),
    )
    response = client.post(
        "/transactions",
        json=body,
        headers={
            "Authorization": f"Bearer {access_token}",
            "X-Transaction-Token": transaction_token,
        },
    )

    assert response.status_code == 401
    with Session(isolated_engine) as session:
        assert session.exec(select(Transaction)).all() == []
        assert session.exec(select(UsedTransactionJTI)).all() == []


def test_submit_rolls_back_jti_if_transaction_insert_fails(
    client: TestClient, isolated_engine: Engine
) -> None:
    body, headers, _ = _prepared_transaction(client)

    def fail_after_jti_insert(mapper: object, connection: object, target: object) -> None:
        raise RuntimeError("synthetic persistence failure")

    event.listen(UsedTransactionJTI, "after_insert", fail_after_jti_insert)
    try:
        response = client.post("/transactions", json=body, headers=headers)
    finally:
        event.remove(UsedTransactionJTI, "after_insert", fail_after_jti_insert)

    assert response.status_code == 500
    with Session(isolated_engine) as session:
        assert session.exec(select(Transaction)).all() == []
        assert session.exec(select(UsedTransactionJTI)).all() == []
