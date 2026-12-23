from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlmodel import Session

from src.Controller.AuthDependencies import get_current_user
from src.Requests.TransactionRequest import (
    TransactionCreateResponse,
    TransactionPrepareResponse,
    TransactionRequest,
)
from src.Services.Cryptograph.JWTService import TRANSACTION_TOKEN_LIFETIME
from src.Services.TransactionService import (
    InvalidTransactionTokenError,
    TransactionHashMismatchError,
    TransactionTokenAlreadyUsedError,
    prepare_transaction as service_prepare_transaction,
    save_transaction as service_save_transaction,
)
from src.core.database import get_session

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
    status_code=status.HTTP_201_CREATED,
    response_model=TransactionCreateResponse,
    description=(
        "Menerima access token melalui Authorization: Bearer <token> dan "
        "token transaksi melalui X-Transaction-Token. Token sekali pakai "
        "diverifikasi sebelum transaksi disimpan."
    ),
)
def create_transaction(
    request: TransactionRequest,
    _: dict = Depends(get_current_user),
    session: Session = Depends(get_session),
    transaction_token: Annotated[
        str, Header(alias="X-Transaction-Token", description="Token transaksi")
    ] = ...,
) -> TransactionCreateResponse:
    try:
        saved_transaction = service_save_transaction(
            request,
            transaction_token,
            session,
        )
    except InvalidTransactionTokenError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(exc),
        ) from exc
    except TransactionHashMismatchError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc
    except TransactionTokenAlreadyUsedError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc
    return TransactionCreateResponse(
        status="success",
        transaction_id=saved_transaction.id,
    )
