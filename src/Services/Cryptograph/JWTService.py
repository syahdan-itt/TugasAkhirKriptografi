import os
from datetime import datetime, timedelta, timezone
from uuid import uuid4

import jwt
from dotenv import load_dotenv
from pydantic import ValidationError

from src.Requests.TransactionRequest import TransactionRequest

load_dotenv()

ALGORITHM = "HS256"
TRANSACTION_TOKEN_LIFETIME = timedelta(seconds=60)


class TokenValidationError(ValueError):
    pass


class TokenExpiredError(TokenValidationError):
    pass


def _secret() -> str:
    secret = os.getenv("JWT_SECRET")
    if secret is None or len(secret.encode("utf-8")) < 32:
        raise RuntimeError("JWT_SECRET must contain at least 32 UTF-8 bytes.")
    return secret


def validate_jwt_configuration() -> None:
    _secret()


def _numeric_date(value: datetime) -> int:
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("Token timestamps must be timezone-aware.")
    return int(value.timestamp())


def _encode(payload: dict[str, object]) -> str:
    return jwt.encode(payload, _secret(), algorithm=ALGORITHM)


def create_transaction_token(
    sub: str,
    amount: int,
    *,
    now: datetime | None = None,
    jti: str | None = None,
) -> str:
    issued_at = _numeric_date(now or datetime.now(timezone.utc))
    transaction = TransactionRequest(
        sub=sub,
        jti=jti if jti is not None else str(uuid4()),
        iat=issued_at,
        exp=issued_at + int(TRANSACTION_TOKEN_LIFETIME.total_seconds()),
        amount=amount,
    )
    return _encode(transaction.model_dump())


def verify_transaction_token(token: str) -> TransactionRequest:
    if not isinstance(token, str) or not token:
        raise TokenValidationError("Token must be a non-empty compact JWT.")

    try:
        payload = jwt.decode(
            token,
            _secret(),
            algorithms=[ALGORITHM],
            options={
                "require": ["sub", "jti", "iat", "exp", "amount"],
                "verify_iat": True,
                "verify_exp": True,
            },
        )
    except jwt.ExpiredSignatureError as exc:
        raise TokenExpiredError("Token is expired.") from exc
    except jwt.InvalidTokenError as exc:
        raise TokenValidationError("Token is invalid or expired.") from exc

    try:
        transaction = TransactionRequest.model_validate(payload)
    except ValidationError as exc:
        raise TokenValidationError(
            "Token claims do not match the transaction contract."
        ) from exc

    if transaction.exp - transaction.iat > int(
        TRANSACTION_TOKEN_LIFETIME.total_seconds()
    ):
        raise TokenValidationError("Transaction token lifetime exceeds 60 seconds.")

    return transaction
