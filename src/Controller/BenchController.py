from typing import Annotated

from fastapi import APIRouter, Header

from src.core import rejection_log as rl
from src.Requests.TransactionRequest import TransactionRequest
from src.Services import BenchService as svc
from src.Services.Cryptograph.JWTService import TokenValidationError

router = APIRouter(prefix="/bench", tags=["Benchmark"])


@router.post("/baseline", description="Skenario A: tanpa JWT, hash dan database.")
async def baseline(body: TransactionRequest):
    return svc.process_baseline(body)


@router.post("/jwt", description="Skenario B: satu verifikasi access token.")
async def jwt_only(
    body: TransactionRequest,
    authorization: Annotated[str | None, Header()] = None,
):
    try:
        return svc.process_jwt(body, authorization)
    except TokenValidationError as exc:
        raise rl.Rejection(401, rl.TOKEN, "Invalid access token.") from exc


@router.post(
    "/jwt-hash", description="Skenario C: dua verifikasi token dan hash body."
)
async def jwt_hash(
    body: TransactionRequest,
    transaction_token: Annotated[str, Header(alias="X-Transaction-Token")],
    authorization: Annotated[str | None, Header()] = None,
):
    try:
        return svc.process_jwt_hash(body, authorization, transaction_token)
    except TokenValidationError as exc:
        raise rl.Rejection(401, rl.TOKEN, "Invalid token.") from exc
    except svc.HashMismatch as exc:
        raise rl.Rejection(
            400, rl.HASH_MISMATCH, "Transaction body does not match token."
        ) from exc
