"""Pemrosesan pembanding A/B/C tanpa database (kartu 016)."""
import hashlib
import hmac
import json

from src.Requests.TransactionRequest import TransactionRequest
from src.Services.Cryptograph.JWTService import (
    TokenValidationError,
    verify_access_token,
    verify_transaction_token,
)


def canonical_hash(body: TransactionRequest) -> str:
    """SHA-256 dari JSON kanonik (kunci terurut, tanpa spasi)."""
    canonical = json.dumps(
        body.model_dump(), sort_keys=True, separators=(",", ":"), ensure_ascii=False
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def bearer_token(authorization: str | None) -> str:
    scheme, _, token = (authorization or "").partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise TokenValidationError("Missing bearer token.")
    return token


def process_baseline(body: TransactionRequest) -> dict:
    return {"scenario": "A", "amount": body.amount}


def process_jwt(body: TransactionRequest, authorization: str | None) -> dict:
    claims = verify_access_token(bearer_token(authorization))
    return {"scenario": "B", "sub": claims["sub"], "amount": body.amount}


def process_jwt_hash(
    body: TransactionRequest, authorization: str | None, transaction_token: str
) -> dict:
    claims = verify_access_token(bearer_token(authorization))
    tx_claims = verify_transaction_token(transaction_token)
    if not hmac.compare_digest(str(tx_claims["tx_hash"]), canonical_hash(body)):
        raise HashMismatch()
    return {"scenario": "C", "sub": claims["sub"], "amount": body.amount}


class HashMismatch(ValueError):
    pass
