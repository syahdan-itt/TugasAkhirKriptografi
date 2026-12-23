"""Business rules shared by A (plain JSON) and B (JWT) transaction requests."""
from datetime import datetime, timezone

from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlmodel import Session

from src.Entities import Transaction, UsedTransactionJTI
from src.Requests.TransactionRequest import TransactionRequest
from src.Services.Cryptograph.JWTService import (
    TokenExpiredError,
    TokenValidationError,
    verify_transaction_token,
)
from src.Responses.TransactionResponse import TransactionAccepted

MAX_LIFETIME_SECONDS = 60

SCHEMA_INVALID = "schema_invalid"
TOKEN_MISSING = "token_missing"
TOKEN_INVALID = "token_invalid"
TOKEN_EXPIRED = "token_expired"
TRANSACTION_EXPIRED = "transaction_expired"
JTI_REUSED = "jti_reused"


class TransactionRejected(Exception):
    """A request refused by validation; mapped to HTTP 422 by the API layer."""

    def __init__(self, category: str, detail: str) -> None:
        super().__init__(detail)
        self.category = category
        self.detail = detail


def enforce_transaction_rules(
    transaction: TransactionRequest, *, now: datetime | None = None
) -> None:
    """Data rules applied identically on both paths, after schema validation."""
    current = int((now or datetime.now(timezone.utc)).timestamp())
    if transaction.exp <= current:
        raise TransactionRejected(TRANSACTION_EXPIRED, "Transaction has expired.")
    if transaction.iat > current:
        raise TransactionRejected(
            SCHEMA_INVALID, "Transaction iat must not be in the future."
        )
    if transaction.exp - transaction.iat > MAX_LIFETIME_SECONDS:
        raise TransactionRejected(
            SCHEMA_INVALID,
            f"Transaction lifetime must not exceed {MAX_LIFETIME_SECONDS} seconds.",
        )


def accepted(transaction: TransactionRequest) -> TransactionAccepted:
    return TransactionAccepted(transaction=transaction)


def process_plain_transaction(transaction: TransactionRequest) -> TransactionAccepted:
    """A: the already schema-validated JSON is accepted as-is.

    No token or cryptographic check happens here, so the server cannot tell
    whether the amount was altered after the sender composed the request.
    """
    enforce_transaction_rules(transaction)
    return accepted(transaction)


def verify_jwt_transaction(token: str) -> TransactionRequest:
    """B, step 1: HS256 verification, then the same data rules as A.

    The returned object is the only source of transaction data for B; the
    request body itself is never trusted. Nothing is written to a database here.
    """
    try:
        transaction = verify_transaction_token(token)
    except TokenExpiredError as exc:
        raise TransactionRejected(TOKEN_EXPIRED, "Token has expired.") from exc
    except TokenValidationError as exc:
        raise TransactionRejected(TOKEN_INVALID, "Token is not valid.") from exc
    enforce_transaction_rules(transaction)
    return transaction


def process_jwt_transaction(
    token: str, session: Session | None
) -> TransactionAccepted:
    """B. ``session`` is ``None`` only in benchmark mode: verify, do not store."""
    transaction = verify_jwt_transaction(token)
    if session is not None:
        store_transaction(session, transaction)
    return accepted(transaction)


def store_transaction(session: Session, transaction: TransactionRequest) -> None:
    """B, step 2 (functional mode only): persist the transaction and its jti.

    Both rows are written in one database transaction. The primary key on
    ``used_transaction_jti.jti`` (and the unique index on ``transaction.jti``)
    makes concurrent reuse fail in the database itself, not in a racy
    read-then-write check.
    """
    session.add(Transaction(**transaction.model_dump()))
    session.add(UsedTransactionJTI(jti=transaction.jti))
    try:
        session.commit()
    except IntegrityError as exc:
        session.rollback()
        raise TransactionRejected(JTI_REUSED, "Transaction jti was already used.") from exc
    except SQLAlchemyError:
        session.rollback()
        raise
