"""U9-U11, adapted to the five-attribute contract (no separate hash body and no
recipient). U9 and U10 reuse the mechanism proven by U5 on B, so B's rejection
here is not counted as independent evidence beyond U5; what is new is the
side-by-side comparison with A."""
import logging

import pytest
from sqlmodel import Session, select

from src.Entities import Transaction, UsedTransactionJTI
from tests.factories import make_pair, make_payload, next_jti, tamper_payload

A, B = "/transaction-without-jwt", "/transaction"
LOGGER = "jeson.rejections"


def rows(engine) -> tuple[int, int]:
    with Session(engine) as session:
        return (
            len(session.exec(select(Transaction)).all()),
            len(session.exec(select(UsedTransactionJTI)).all()),
        )


@pytest.mark.parametrize(
    "case,field,new_value",
    [("U9-amount", "amount", 15_000), ("U10-sub", "sub", "rekening-999")],
)
def test_changed_valid_value_is_accepted_by_a_and_rejected_by_b(
    client, db_engine, caplog, case, field, new_value
) -> None:
    caplog.set_level(logging.INFO, logger=LOGGER)
    original, signed_body = make_pair()  # fresh jti, never sent before
    changed_plain = {**make_payload(), field: new_value}  # fresh jti for A
    changed_token = tamper_payload(signed_body["transaction"], **{field: new_value})

    response_a = client.post(A, json=changed_plain)
    response_b = client.post(B, json={"transaction": changed_token})

    assert response_a.status_code == 200  # A cannot detect the change
    assert response_a.json()["transaction"][field] == new_value
    assert response_b.status_code == 422  # signature no longer matches
    assert response_b.json()["category"] == "token_invalid"
    assert rows(db_engine) == (0, 0)  # zero writes on B
    logged = [r.getMessage() for r in caplog.records if r.name == LOGGER]
    assert len(logged) == 1 and "route=/transaction " in logged[0]
    assert "category=token_invalid" in logged[0]
    # The genuine, untouched token is still valid: only the change was refused.
    assert client.post(B, json=signed_body).status_code == 200


def test_changed_value_that_is_correctly_resigned_is_a_different_transaction(client) -> None:
    """Re-signing with the real key is a legitimate new transaction, not tampering."""
    from tests.factories import sign

    original = make_payload(amount=10_000)
    resigned = {**original, "amount": 15_000, "jti": next_jti()}

    assert client.post(B, json={"transaction": sign(resigned)}).status_code == 200


def test_u11_second_use_of_same_valid_token_is_rejected(client, db_engine, caplog) -> None:
    payload, body = make_pair()
    caplog.set_level(logging.INFO, logger=LOGGER)

    first = client.post(B, json=body)
    second = client.post(B, json=body)

    assert first.status_code == 200
    assert second.status_code == 422
    assert second.json()["category"] == "jti_reused"
    assert rows(db_engine) == (1, 1)
    logged = [r.getMessage() for r in caplog.records if r.name == LOGGER]
    assert len(logged) == 1 and "category=jti_reused" in logged[0]
    with Session(db_engine) as session:
        assert session.exec(select(Transaction)).one().jti == payload["jti"]
        assert session.exec(select(UsedTransactionJTI)).one().jti == payload["jti"]


def test_plain_path_has_no_replay_protection(client) -> None:
    """A is a stateless control: the same body is accepted twice (documented limit)."""
    body = make_payload()

    assert client.post(A, json=body).status_code == 200
    assert client.post(A, json=body).status_code == 200
