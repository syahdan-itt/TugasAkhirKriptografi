from fastapi import APIRouter, HTTPException, status

from src.Requests.JWTTransactionRequest import JWTTransactionRequest
from src.Requests.TransactionRequest import TransactionRequest

router = APIRouter(tags=["Transaction integrity"])


@router.post(
    "/transaction-without-jwt",
    status_code=status.HTTP_501_NOT_IMPLEMENTED,
    description="A · Plain JSON transaction request without JWT.",
)
async def transaction_without_jwt(request: TransactionRequest) -> None:
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Plain JSON transaction processing is scheduled in task 009.",
    )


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
