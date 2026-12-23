from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from src.Controller.TransactionController import router as transaction_router
from src.core.database import init_db


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(transaction_router)

@app.get("/")
def main():
    from src.Services.Cryptograph.JWTService import generate_token, default_header
    payload: dict = {
        "status": "success",
        "message": "Welcome to the Transaction API",
    }

    return JSONResponse(payload, 200)