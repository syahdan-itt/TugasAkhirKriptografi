from collections.abc import Iterator

from sqlmodel import Session
from fastapi import APIRouter, Depends

from src.core import database
from src.core.config import is_benchmark_mode

from src.Requests.JWTTransactionRequest import JWTTransactionRequest
from src.Requests.TransactionRequest import TransactionRequest
from src.Responses.TransactionResponse import TransactionAccepted
from src.Services.TransactionService import (
    process_jwt_transaction,
    process_plain_transaction,
)

router = APIRouter(tags=["Transaction integrity"])


def get_transaction_session() -> Iterator[Session | None]:
    """Per-request database session; ``None`` in benchmark mode (no database).

    Tests override this dependency.
    """
    if is_benchmark_mode():
        yield None
    else:
        yield from database.get_session()


@router.post(
    "/transaction-without-jwt",
    response_model=TransactionAccepted,
    description=(
        "A · Plain JSON request without JWT. Schema and data rules are the same "
        "as B, but nothing proves the data was unchanged after it was composed."
    ),
)
def transaction_without_jwt(request: TransactionRequest) -> TransactionAccepted:
    return process_plain_transaction(request)


@router.post(
    "/transaction",
    response_model=TransactionAccepted,
    description=(
        "B · One compact JWT (HS256) in `transaction`, no user authentication. "
        "The signature and claims are verified before any transaction data is used."
    ),
)
def transaction_with_jwt(
    request: JWTTransactionRequest,
    session: Session | None = Depends(get_transaction_session),
) -> TransactionAccepted:
    return process_jwt_transaction(request.transaction, session)
