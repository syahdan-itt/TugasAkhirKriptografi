from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from src.core.rejection_log import log_rejection
from src.Services.TransactionService import (
    SCHEMA_INVALID,
    TOKEN_MISSING,
    TransactionRejected,
)

JWT_ROUTE = "/transaction"


def _sanitized_errors(exc: RequestValidationError) -> list[dict[str, object]]:
    # FastAPI's default body echoes the offending input (possibly a raw JWT).
    return [
        {"loc": list(error["loc"]), "msg": error["msg"], "type": error["type"]}
        for error in exc.errors()
    ]


def _category(request: Request, exc: RequestValidationError) -> str:
    if request.url.path == JWT_ROUTE:
        for error in exc.errors():
            location = tuple(error["loc"])
            if error["type"] in {"missing", "string_too_short"} and location in {
                ("body",),
                ("body", "transaction"),
            }:
                return TOKEN_MISSING
    return SCHEMA_INVALID


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(TransactionRejected)
    async def handle_rejected(
        request: Request, exc: TransactionRejected
    ) -> JSONResponse:
        log_rejection(
            request.url.path, status.HTTP_422_UNPROCESSABLE_CONTENT, exc.category
        )
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"category": exc.category, "detail": exc.detail},
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation(request: Request, exc: RequestValidationError) -> JSONResponse:
        category = _category(request, exc)
        log_rejection(request.url.path, status.HTTP_422_UNPROCESSABLE_CONTENT, category)
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"category": category, "detail": _sanitized_errors(exc)},
        )
