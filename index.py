from fastapi import FastAPI
from src.Controller.TransactionController import router as transaction_router
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.include_router(transaction_router)

@app.get("/")
def main():
    from src.Services.Cryptograph.JWTService import generate_signature, default_header
    payload: dict = {
        "status": "success",
        "message": "Welcome to the Transaction API",
        "amount": 1000,
    }
    return {
        "token": generate_signature(default_header, payload)
    }