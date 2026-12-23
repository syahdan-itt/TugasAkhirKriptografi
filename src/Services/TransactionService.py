import hashlib
import hmac
import json

from sqlalchemy.exc import IntegrityError
from sqlmodel import Session

from src.Entities.Transaction import Transaction
from src.Entities.UsedTransactionJTI import UsedTransactionJTI
from src.Requests.TransactionRequest import TransactionRequest
from src.Services.Cryptograph.JWTService import (
    TokenValidationError,
    create_transaction_token,
    verify_transaction_token,
)


def canonical_transaction_bytes(transaction: TransactionRequest) -> bytes:
    payload = transaction.model_dump(mode="json")
    return json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")


def canonical_transaction_hash(transaction: TransactionRequest) -> str:
    return hashlib.sha256(canonical_transaction_bytes(transaction)).hexdigest()


def prepare_transaction(transaction: TransactionRequest) -> str:
    return create_transaction_token(canonical_transaction_hash(transaction))


class InvalidTransactionTokenError(ValueError):
    pass


class TransactionHashMismatchError(ValueError):
    pass


class TransactionTokenAlreadyUsedError(ValueError):
    pass


def save_transaction(
    transaction: TransactionRequest,
    transaction_token: str,
    session: Session,
) -> Transaction:
    try:
        claims = verify_transaction_token(transaction_token)
    except TokenValidationError as exc:
        raise InvalidTransactionTokenError(
            "Transaction token is invalid or expired."
        ) from exc

    expected_hash = str(claims["tx_hash"])
    actual_hash = canonical_transaction_hash(transaction)
    if not hmac.compare_digest(expected_hash, actual_hash):
        raise TransactionHashMismatchError(
            "Transaction body does not match its prepared token."
        )

    jti = str(claims["jti"])
    saved_transaction = Transaction(
        sender=transaction.sender,
        recipient=transaction.recipient,
        amount=transaction.amount,
    )
    try:
        with session.begin():
            if session.get(UsedTransactionJTI, jti) is not None:
                raise TransactionTokenAlreadyUsedError(
                    "Transaction token has already been used."
                )
            session.add(UsedTransactionJTI(jti=jti))
            session.add(saved_transaction)
    except IntegrityError as exc:
        if session.get(UsedTransactionJTI, jti) is not None:
            raise TransactionTokenAlreadyUsedError(
                "Transaction token has already been used."
            ) from exc
        raise
    return saved_transaction
