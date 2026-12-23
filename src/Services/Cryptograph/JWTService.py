import os
from datetime import datetime, timedelta, timezone
from uuid import uuid4

import jwt
from dotenv import load_dotenv

load_dotenv()

ALGORITHM = "HS256"
ACCESS_TOKEN_LIFETIME = timedelta(minutes=15)
TRANSACTION_TOKEN_LIFETIME = timedelta(seconds=60)


class TokenValidationError(ValueError):
    pass


def _secret() -> str:
    secret = os.getenv("JWT_SECRET")
    if secret is None or len(secret.encode("utf-8")) < 32:
        raise RuntimeError("JWT_SECRET must contain at least 32 UTF-8 bytes.")
    return secret


def validate_jwt_configuration() -> None:
    _secret()


def _numeric_date(value: datetime) -> int:
    return int(value.timestamp())


def _encode(payload: dict[str, object]) -> str:
    return jwt.encode(payload, _secret(), algorithm=ALGORITHM)


def create_access_token(
    subject: str,
    role: str,
    *,
    now: datetime | None = None,
    jti: str | None = None,
) -> str:
    if not subject or not role:
        raise ValueError("Access tokens require a subject and role.")

    issued_at = now or datetime.now(timezone.utc)
    if issued_at.tzinfo is None:
        raise ValueError("Token timestamps must be timezone-aware.")

    return _encode(
        {
            "token_type": "access",
            "sub": subject,
            "role": role,
            "iat": _numeric_date(issued_at),
            "exp": _numeric_date(issued_at + ACCESS_TOKEN_LIFETIME),
            "jti": jti or str(uuid4()),
        }
    )


def create_transaction_token(
    tx_hash: str,
    *,
    now: datetime | None = None,
    jti: str | None = None,
) -> str:
    if not tx_hash:
        raise ValueError("Transaction tokens require a transaction hash.")

    issued_at = now or datetime.now(timezone.utc)
    if issued_at.tzinfo is None:
        raise ValueError("Token timestamps must be timezone-aware.")

    return _encode(
        {
            "token_type": "transaction",
            "tx_hash": tx_hash,
            "jti": jti or str(uuid4()),
            "iat": _numeric_date(issued_at),
            "exp": _numeric_date(issued_at + TRANSACTION_TOKEN_LIFETIME),
        }
    )


def _decode(
    token: str,
    *,
    token_type: str,
    required_claims: list[str],
) -> dict[str, object]:
    try:
        payload = jwt.decode(
            token,
            _secret(),
            algorithms=[ALGORITHM],
            options={"require": required_claims},
        )
    except jwt.InvalidTokenError as exc:
        raise TokenValidationError("Token is invalid or expired.") from exc

    if payload.get("token_type") != token_type:
        raise TokenValidationError(f"Expected a {token_type} token.")
    if not isinstance(payload.get("jti"), str) or not payload["jti"]:
        raise TokenValidationError("Token jti must be a non-empty string.")
    return payload


def verify_access_token(token: str) -> dict[str, object]:
    payload = _decode(
        token,
        token_type="access",
        required_claims=["sub", "role", "iat", "exp", "jti"],
    )
    if not isinstance(payload.get("sub"), str) or not payload["sub"]:
        raise TokenValidationError("Access token sub must be a non-empty string.")
    if not isinstance(payload.get("role"), str) or not payload["role"]:
        raise TokenValidationError("Access token role must be a non-empty string.")
    return payload


def verify_transaction_token(token: str) -> dict[str, object]:
    payload = _decode(
        token,
        token_type="transaction",
        required_claims=["tx_hash", "jti", "exp"],
    )
    if not isinstance(payload.get("tx_hash"), str) or not payload["tx_hash"]:
        raise TokenValidationError(
            "Transaction token tx_hash must be a non-empty string."
        )
    return payload
