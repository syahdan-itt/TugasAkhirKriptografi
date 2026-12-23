from datetime import datetime, timezone

import jwt
import pytest

from src.Requests.TransactionRequest import TransactionRequest
from src.Services.Cryptograph.JWTService import (
    TokenValidationError,
    create_transaction_token,
    verify_transaction_token,
)

TEST_SECRET = "test-secret-with-at-least-32-bytes"


def _payload(now: int) -> dict[str, object]:
    return {
        "sub": "rekening-001",
        "jti": "txn-test-0001",
        "iat": now,
        "exp": now + 60,
        "amount": 10_000,
    }


def _sign(payload: dict[str, object], secret: str = TEST_SECRET) -> str:
    return jwt.encode(payload, secret, algorithm="HS256")


def test_create_and_verify_round_trip_exact_five_claims(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("JWT_SECRET", TEST_SECRET)
    now = datetime.now(timezone.utc).replace(microsecond=0)
    issued_at = int(now.timestamp())

    token = create_transaction_token(
        "rekening-001",
        10_000,
        now=now,
        jti="txn-test-0001",
    )
    claims = jwt.decode(token, TEST_SECRET, algorithms=["HS256"])
    verified = verify_transaction_token(token)

    assert jwt.get_unverified_header(token)["alg"] == "HS256"
    assert set(claims) == {"sub", "jti", "iat", "exp", "amount"}
    assert claims == {
        "sub": "rekening-001",
        "jti": "txn-test-0001",
        "iat": issued_at,
        "exp": issued_at + 60,
        "amount": 10_000,
    }
    assert isinstance(verified, TransactionRequest)
    assert verified.model_dump() == claims


def test_generator_assigns_a_unique_jti_when_not_provided(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("JWT_SECRET", TEST_SECRET)

    first = verify_transaction_token(
        create_transaction_token("rekening-001", 10_000)
    )
    second = verify_transaction_token(
        create_transaction_token("rekening-001", 10_000)
    )

    assert first.jti != second.jti
    assert len(first.jti) == 36


def test_verification_rejects_missing_or_extra_claims(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("JWT_SECRET", TEST_SECRET)
    now = int(datetime.now(timezone.utc).timestamp())

    missing = _payload(now)
    del missing["amount"]
    extra = {**_payload(now), "role": "admin"}

    with pytest.raises(TokenValidationError):
        verify_transaction_token(_sign(missing))
    with pytest.raises(TokenValidationError):
        verify_transaction_token(_sign(extra))


def test_verification_rejects_invalid_claim_types_and_bounds(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("JWT_SECRET", TEST_SECRET)
    now = int(datetime.now(timezone.utc).timestamp())
    invalid_payloads = [
        {**_payload(now), "amount": True},
        {**_payload(now), "amount": 2_147_483_648},
        {**_payload(now), "iat": str(now)},
        {**_payload(now), "sub": ""},
    ]

    for payload in invalid_payloads:
        with pytest.raises(TokenValidationError):
            verify_transaction_token(_sign(payload))


def test_verification_rejects_invalid_temporal_claims(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("JWT_SECRET", TEST_SECRET)
    now = int(datetime.now(timezone.utc).timestamp())
    invalid_payloads = [
        {**_payload(now), "iat": now - 120, "exp": now - 60},
        {**_payload(now), "iat": now + 60, "exp": now + 120},
        {**_payload(now), "iat": now + 30, "exp": now + 60},
        {**_payload(now), "iat": now - 10, "exp": now + 100},
    ]

    for payload in invalid_payloads:
        with pytest.raises(TokenValidationError):
            verify_transaction_token(_sign(payload))


def test_verification_rejects_wrong_algorithm_and_tampering(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("JWT_SECRET", TEST_SECRET)
    now = int(datetime.now(timezone.utc).timestamp())
    hs384_token = jwt.encode(_payload(now), TEST_SECRET, algorithm="HS384")
    valid_token = _sign(_payload(now))
    header, body, signature = valid_token.split(".")
    tampered_token = ".".join(
        (header, body, ("A" if signature[0] != "A" else "B") + signature[1:])
    )

    with pytest.raises(TokenValidationError):
        verify_transaction_token(hs384_token)
    with pytest.raises(TokenValidationError):
        verify_transaction_token(tampered_token)
    with pytest.raises(TokenValidationError):
        verify_transaction_token("")


@pytest.mark.parametrize("secret", ["x" * 31, "🔐" * 7])
def test_signing_rejects_secrets_shorter_than_256_bits(
    monkeypatch: pytest.MonkeyPatch,
    secret: str,
) -> None:
    monkeypatch.setenv("JWT_SECRET", secret)

    with pytest.raises(RuntimeError, match="32 UTF-8 bytes"):
        create_transaction_token("rekening-001", 10_000)


def test_signing_accepts_a_256_bit_multibyte_secret(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    secret = "🔐" * 8
    monkeypatch.setenv("JWT_SECRET", secret)

    token = create_transaction_token("rekening-001", 10_000)

    assert verify_transaction_token(token).sub == "rekening-001"
