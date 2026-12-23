from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException, status

from src.Controller.AuthDependencies import get_current_user
from src.Requests.TransactionRequest import (
    TransactionPrepareResponse,
    TransactionRequest,
)
from src.Services.Cryptograph.JWTService import TRANSACTION_TOKEN_LIFETIME
from src.Services.TransactionService import (
    prepare_transaction as service_prepare_transaction,
    save_transaction as service_save_transaction,
)

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.post(
    "/prepare",
    response_model=TransactionPrepareResponse,
    description=(
        "Menerima access token melalui Authorization: Bearer <token>. "
        "Mengembalikan token transaksi untuk body kanonik."
    ),
)
def prepare_transaction(
    request: TransactionRequest,
    _: dict = Depends(get_current_user),
) -> TransactionPrepareResponse:
    token = service_prepare_transaction(request)
    return TransactionPrepareResponse(
        transaction_token=token,
        expires_in=int(TRANSACTION_TOKEN_LIFETIME.total_seconds()),
    )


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
