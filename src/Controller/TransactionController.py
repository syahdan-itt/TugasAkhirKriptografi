from typing import Annotated

from fastapi import APIRouter, Header, HTTPException, status

from src.Requests.TransactionRequest import TransactionRequest
from src.Services.TransactionService import (
    prepare_transaction as service_prepare_transaction,
    save_transaction as service_save_transaction,
)

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.post(
    "/prepare",
    status_code=status.HTTP_501_NOT_IMPLEMENTED,
    description=(
        "Menerima access token melalui Authorization: Bearer <token>. "
        "Penerbitan token transaksi belum diimplementasikan."
    ),
)
async def prepare_transaction(
    request: TransactionRequest,
    authorization: Annotated[str, Header(description="Bearer access token")],
) -> None:
    try:
        service_prepare_transaction(request, authorization)
    except NotImplementedError as exc:
        raise HTTPException(
            status_code=status.HTTP_501_NOT_IMPLEMENTED,
            detail=str(exc),
        ) from exc


@router.post(
    "",
    status_code=status.HTTP_501_NOT_IMPLEMENTED,
    description=(
        "Menerima access token melalui Authorization: Bearer <token> dan "
        "token transaksi melalui X-Transaction-Token. Verifikasi dan penyimpanan "
        "belum diimplementasikan."
    ),
)
async def create_transaction(
    request: TransactionRequest,
    authorization: Annotated[str, Header(description="Bearer access token")],
    transaction_token: Annotated[
        str, Header(alias="X-Transaction-Token", description="Token transaksi")
    ],
) -> None:
    try:
        service_save_transaction(request, authorization, transaction_token)
    except NotImplementedError as exc:
        raise HTTPException(
            status_code=status.HTTP_501_NOT_IMPLEMENTED,
            detail=str(exc),
        ) from exc
