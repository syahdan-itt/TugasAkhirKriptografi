import pytest

from src.Services import TransactionService
from tests.factories import make_payload

URL = "/transaction-without-jwt"


def test_valid_plain_transaction_is_accepted(client) -> None:
    payload = make_payload()

    response = client.post(URL, json=payload)

    assert response.status_code == 200
    assert response.json() == {"status": "accepted", "transaction": payload}


def test_changed_but_valid_amount_is_also_accepted(client) -> None:
    """A cannot prove integrity: any schema-valid amount is accepted."""
    original = make_payload(amount=10_000)
    changed = {**original, "amount": 15_000}

    assert client.post(URL, json=original).status_code == 200
    response = client.post(URL, json=changed)

    assert response.status_code == 200
    assert response.json()["transaction"]["amount"] == 15_000


@pytest.mark.parametrize("missing", ["sub", "jti", "iat", "exp", "amount"])
def test_missing_attribute_is_rejected(client, missing: str) -> None:
    payload = make_payload()
    del payload[missing]

    response = client.post(URL, json=payload)

    assert response.status_code == 422
    assert response.json()["category"] == "schema_invalid"


@pytest.mark.parametrize(
    "field,value",
    [
        ("amount", "10000"),
        ("amount", 100.5),
        ("amount", 0),
        ("amount", -5),
        ("sub", ""),
        ("iat", "1800000000"),
        ("jti", 123),
    ],
)
def test_wrong_type_or_value_is_rejected(client, field: str, value: object) -> None:
    response = client.post(URL, json={**make_payload(), field: value})

    assert response.status_code == 422


def test_extra_attribute_is_rejected(client) -> None:
    assert client.post(URL, json={**make_payload(), "role": "admin"}).status_code == 422


def test_expired_payload_gets_the_same_rule_as_b(client) -> None:
    from datetime import timedelta

    from tests.factories import utc_now

    payload = make_payload(now=utc_now() - timedelta(seconds=120))

    response = client.post(URL, json=payload)

    assert response.status_code == 422
    assert response.json()["category"] == "transaction_expired"


def test_error_body_does_not_echo_the_submitted_input(client) -> None:
    response = client.post(URL, json={**make_payload(), "sub": "rahasia-sub", "amount": "x"})

    assert response.status_code == 422
    assert "rahasia-sub" not in response.text


def test_plain_path_never_calls_the_jwt_verifier(client, monkeypatch) -> None:
    def forbidden(*_: object, **__: object) -> None:
        raise AssertionError("JWT verifier must not run on path A")

    monkeypatch.setattr("src.Services.Cryptograph.JWTService.verify_transaction_token", forbidden)
    monkeypatch.setattr("src.Services.Cryptograph.JWTService.jwt.decode", forbidden)
    assert not hasattr(TransactionService, "verify_transaction_token")

    assert client.post(URL, json=make_payload()).status_code == 200
