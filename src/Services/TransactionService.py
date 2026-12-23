import hashlib
import json

from src.Requests.TransactionRequest import TransactionRequest
from src.Services.Cryptograph.JWTService import create_transaction_token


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


def save_transaction(
    transaction: TransactionRequest,
    authorization: str,
    transaction_token: str,
) -> None:
    raise NotImplementedError(
        "Transaction verification and persistence are not implemented yet."
    )
