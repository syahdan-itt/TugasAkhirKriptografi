"""Pencatatan penolakan API (kartu 013).

Log hanya memuat waktu (dari formatter logging), endpoint, status dan kategori
alasan. Password, secret, token utuh dan isi transaksi tidak pernah dicatat.
"""
import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

logger = logging.getLogger("jeson.rejection")

AUTH = "auth_failed"
VALIDATION = "validation_failed"
TOKEN = "token_invalid"
HASH_MISMATCH = "hash_mismatch"
JTI_REUSED = "jti_reused"
OTHER = "rejected"

CATEGORIES = {AUTH, VALIDATION, TOKEN, HASH_MISMATCH, JTI_REUSED, OTHER}
_STATUS_DEFAULT = {
    401: TOKEN,
    403: AUTH,
    409: JTI_REUSED,
    422: VALIDATION,
}


class Rejection(Exception):
    """Penolakan dengan kategori eksplisit; ditangani oleh handler aplikasi."""

    def __init__(self, status_code: int, category: str, detail: str):
        super().__init__(detail)
        self.status_code = status_code
        self.category = category if category in CATEGORIES else OTHER
        self.detail = detail


def log_rejection(request: Request, status_code: int, category: str) -> None:
    logger.warning(
        "rejected endpoint=%s %s status=%d category=%s",
        request.method,
        request.url.path,
        status_code,
        category,
    )


def register_rejection_handlers(app: FastAPI) -> None:
    @app.exception_handler(Rejection)
    async def _rejection(request: Request, exc: Rejection):
        log_rejection(request, exc.status_code, exc.category)
        return JSONResponse({"detail": exc.detail}, exc.status_code)

    @app.exception_handler(RequestValidationError)
    async def _validation(request: Request, exc: RequestValidationError):
        log_rejection(request, 422, VALIDATION)
        # Tidak menyertakan input mentah agar nilai sensitif tidak bocor.
        errors = [
            {"loc": e.get("loc"), "msg": e.get("msg"), "type": e.get("type")}
            for e in exc.errors()
        ]
        return JSONResponse({"detail": errors}, 422)

    @app.exception_handler(StarletteHTTPException)
    async def _http(request: Request, exc: StarletteHTTPException):
        # 5xx (mis. 501) bukan penolakan klien, jadi tidak dicatat.
        if 400 <= exc.status_code < 500:
            log_rejection(
                request, exc.status_code, _STATUS_DEFAULT.get(exc.status_code, OTHER)
            )
        return JSONResponse(
            {"detail": exc.detail}, exc.status_code, headers=exc.headers
        )
