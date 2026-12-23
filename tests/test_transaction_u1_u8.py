"""U1-U8 for POST /transaction (path B). Each case first proves, with PyJWT
directly, that its input fails for the intended reason, then checks the API
result, the rejection log and the absence of any database write."""
import logging
from datetime import timedelta

import jwt
import pytest
from sqlmodel import Session, select

from src.Entities import Transaction, UsedTransactionJTI
from tests.factories import (
    alg_none_token,
    corrupt_signature,
    make_pair,
    make_payload,
    sign,
    tamper_payload,
    utc_now,
)

URL = "/transaction"
OTHER_SECRET = "secret-berbeda-untuk-uji-" + "x" * 32


def rows(engine) -> tuple[int, int]:
    with Session(engine) as session:
        return (
            len(session.exec(select(Transaction)).all()),
            len(session.exec(select(UsedTransactionJTI)).all()),
        )


def _valid() -> str:
    return make_pair()[1]["transaction"]


# id, request body, expected category, PyJWT exception proving the cause (None = schema level)
REJECTIONS = [
    ("U2-tanpa-jwt", lambda s: {}, "token_missing", None),
    ("U3-format-rusak", lambda s: {"transaction": "bukan.token-jwt"}, "token_invalid", jwt.DecodeError),
    ("U4-signature-tidak-valid", lambda s: {"transaction": corrupt_signature(_valid())}, "token_invalid", jwt.InvalidSignatureError),
    ("U5-payload-berubah", lambda s: {"transaction": tamper_payload(_valid(), amount=15_000)}, "token_invalid", jwt.InvalidSignatureError),
    ("U6-alg-none", lambda s: {"transaction": alg_none_token(make_payload())}, "token_invalid", jwt.InvalidAlgorithmError),
    ("U7-secret-berbeda", lambda s: {"transaction": sign(make_payload(), secret=OTHER_SECRET)}, "token_invalid", jwt.InvalidSignatureError),
    ("U8-token-kedaluwarsa", lambda s: {"transaction": sign(make_payload(now=utc_now() - timedelta(seconds=180)))}, "token_expired", jwt.ExpiredSignatureError),
]


def test_u1_valid_token_returns_200_and_is_stored_once(client, db_engine) -> None:
    payload, body = make_pair(amount=10_000)

    response = client.post(URL, json=body)

    assert response.status_code == 200
    assert response.json() == {"status": "accepted", "transaction": payload}
    assert rows(db_engine) == (1, 1)


@pytest.mark.parametrize("case_id,build,category,cause", REJECTIONS, ids=[c[0] for c in REJECTIONS])
def test_rejected_case_has_the_intended_reason(
    client, db_engine, caplog, isolated_secret, case_id, build, category, cause
) -> None:
    caplog.set_level(logging.INFO, logger="jeson.rejections")
    body = build(isolated_secret)

    if cause is not None:  # the input really fails for the stated reason
        with pytest.raises(cause):
            jwt.decode(body["transaction"], isolated_secret, algorithms=["HS256"])

    response = client.post(URL, json=body)

    assert response.status_code == 422
    assert response.json()["category"] == category
    logged = [r.getMessage() for r in caplog.records if r.name == "jeson.rejections"]
    assert len(logged) == 1 and f"category={category}" in logged[0] and "route=/transaction " in logged[0]
    assert rows(db_engine) == (0, 0)


def test_u5_changed_amount_is_rejected_while_original_token_still_works(client, db_engine) -> None:
    _, body = make_pair(amount=10_000)
    tampered = {"transaction": tamper_payload(body["transaction"], amount=15_000)}

    assert client.post(URL, json=tampered).status_code == 422
    assert rows(db_engine) == (0, 0)
    assert client.post(URL, json=body).status_code == 200
    assert rows(db_engine) == (1, 1)


def test_a_valid_plain_control_is_separate_from_u2(client) -> None:
    """Control: A with a valid body is 200, unlike U2 (B without a JWT)."""
    assert client.post("/transaction-without-jwt", json=make_payload()).status_code == 200
    assert client.post(URL, json={}).status_code == 422
