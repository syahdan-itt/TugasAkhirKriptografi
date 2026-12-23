from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from src.Controller.TransactionController import router as transaction_router
from src.core.config import is_benchmark_mode
from src.core.database import init_db
from src.core.errors import register_exception_handlers
from src.Services.Cryptograph.JWTService import validate_jwt_configuration


@asynccontextmanager
async def lifespan(_: FastAPI):
    validate_jwt_configuration()
    if not is_benchmark_mode():  # also validates TRANSACTION_MODE at startup
        init_db()
    yield


app = FastAPI(lifespan=lifespan)

register_exception_handlers(app)
app.include_router(transaction_router)
app.mount(
    "/demo",
    StaticFiles(directory=Path(__file__).parent / "src" / "static" / "demo", html=True),
    name="demo",
)

@app.get("/")
def main():
    payload: dict = {
        "status": "success",
        "message": "Welcome to the Transaction API",
    }

    return JSONResponse(payload, 200)