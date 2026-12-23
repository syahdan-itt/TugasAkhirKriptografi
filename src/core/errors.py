from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from src.Services.TransactionService import SCHEMA_INVALID, TransactionRejected


def _sanitized_errors(exc: RequestValidationError) -> list[dict[str, object]]:
    # FastAPI's default body echoes the offending input (possibly a raw JWT).
    return [
        {"loc": list(error["loc"]), "msg": error["msg"], "type": error["type"]}
        for error in exc.errors()
    ]


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(TransactionRejected)
    async def handle_rejected(_: Request, exc: TransactionRejected) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"category": exc.category, "detail": exc.detail},
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation(_: Request, exc: RequestValidationError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"category": SCHEMA_INVALID, "detail": _sanitized_errors(exc)},
        )
