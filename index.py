from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from src.Controller.AuthController import (
    profile_router,
    router as auth_router,
)
from src.Controller.TransactionController import router as transaction_router
from src.core.database import init_db
from src.Services.Cryptograph.JWTService import validate_jwt_configuration


@asynccontextmanager
async def lifespan(_: FastAPI):
    validate_jwt_configuration()
    init_db()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(auth_router)
app.include_router(profile_router)
app.include_router(transaction_router)

@app.get("/")
def main():
    payload: dict = {
        "status": "success",
        "message": "Welcome to the Transaction API",
    }

    return JSONResponse(payload, 200)