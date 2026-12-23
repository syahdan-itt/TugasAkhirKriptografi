from collections.abc import Iterator

from sqlmodel import Session
from fastapi import APIRouter, HTTPException, status

from src.core import database

from src.Requests.JWTTransactionRequest import JWTTransactionRequest
from src.Requests.TransactionRequest import TransactionRequest
from src.Responses.TransactionResponse import TransactionAccepted
from src.Services.TransactionService import process_plain_transaction

router = APIRouter(tags=["Transaction integrity"])


def get_transaction_session() -> Iterator[Session]:
    """Per-request database session; tests override this dependency."""
    yield from database.get_session()


@router.post(
    "/transaction-without-jwt",
    response_model=TransactionAccepted,
    description=(
        "A · Plain JSON request without JWT. Schema and data rules are the same "
        "as B, but nothing proves the data was unchanged after it was composed."
    ),
)
async def transaction_without_jwt(request: TransactionRequest) -> TransactionAccepted:
    return process_plain_transaction(request)


@router.post(
    "/transaction",
    status_code=status.HTTP_501_NOT_IMPLEMENTED,
    description="B · A compact JWT signed with HS256, without user authentication.",
)
async def transaction_with_jwt(request: JWTTransactionRequest) -> None:
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="JWT transaction processing is scheduled in task 010.",
    )
