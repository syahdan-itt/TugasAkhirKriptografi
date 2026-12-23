from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from src.Services.TransactionService import transactions_with_jwt, transactions_without_jwt as service_transaction_without_jwt
from src.Requests.JWTTransactionRequest import JWTTransactionRequest
from src.Requests.TransactionRequest import TransactionWitoutJWTRequest

router = APIRouter(prefix="/transaction", tags=["Transaction"])

@router.post("transaction")
async def transaction(request: JWTTransactionRequest):
    return transactions_with_jwt(request.transaction)

@router.post("transaction-without-jwt")
async def transaction_without_jwt(request: TransactionWitoutJWTRequest):
    return JSONResponse(
        service_transaction_without_jwt(request)
    )