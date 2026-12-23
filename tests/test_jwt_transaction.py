from datetime import timedelta

import pytest

from tests.factories import (
    make_pair,
    make_payload,
    sign,
    tamper_payload,
    utc_now,
)

URL = "/transaction"
PLAIN_URL = "/transaction-without-jwt"


def test_valid_token_is_accepted_with_the_same_shape_as_a(client) -> None:
    payload, body = make_pair()

    response_b = client.post(URL, json=body)
    response_a = client.post(PLAIN_URL, json={**payload, "jti": "a-" + payload["jti"]})

    assert response_b.status_code == 200
    assert response_b.json() == {"status": "accepted", "transaction": payload}
    assert response_a.status_code == 200
    assert set(response_a.json()) == set(response_b.json())
    assert set(response_a.json()["transaction"]) == set(response_b.json()["transaction"])


def test_response_never_contains_the_raw_token(client) -> None:
    _, body = make_pair()

    response = client.post(URL, json=body)

    assert body["transaction"] not in response.text


def test_missing_token_is_rejected(client) -> None:
    for body in ({}, {"transaction": ""}):
        response = client.post(URL, json=body)
        assert response.status_code == 422
        assert response.json()["category"] == "token_missing"


def test_extra_field_is_rejected_as_schema_error(client) -> None:
    _, body = make_pair()

    response = client.post(URL, json={**body, "amount": 1})

    assert response.status_code == 422
    assert response.json()["category"] == "schema_invalid"


@pytest.mark.parametrize("token", ["bukan-jwt", "a.b.c", "a.b", "....", "x" * 300])
def test_malformed_token_is_rejected(client, token: str) -> None:
    response = client.post(URL, json={"transaction": token})

    assert response.status_code == 422
    assert response.json()["category"] == "token_invalid"
    assert token not in response.text


def test_tampered_token_is_rejected(client) -> None:
    _, body = make_pair(amount=10_000)

    tampered = tamper_payload(body["transaction"], amount=15_000)
    response = client.post(URL, json={"transaction": tampered})

    assert response.status_code == 422
    assert response.json()["category"] == "token_invalid"


def test_expired_token_is_rejected(client) -> None:
    payload = make_payload(now=utc_now() - timedelta(seconds=120))

    response = client.post(URL, json={"transaction": sign(payload)})

    assert response.status_code == 422
    assert response.json()["category"] == "token_expired"


def test_token_signed_with_other_secret_is_rejected(client) -> None:
    token = sign(make_payload(), secret="rahasia-lain-" + "x" * 40)

    response = client.post(URL, json={"transaction": token})

    assert response.status_code == 422
    assert response.json()["category"] == "token_invalid"


def test_rejected_input_is_not_forwarded_to_the_database(client, db_engine) -> None:
    from sqlmodel import Session, select

    from src.Entities import Transaction

    client.post(URL, json={"transaction": "bukan-jwt"})

    with Session(db_engine) as session:
        assert session.exec(select(Transaction)).all() == []
