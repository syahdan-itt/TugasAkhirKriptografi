from fastapi import FastAPI
from src.Controller.TransactionController import router as transaction_router
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.include_router(transaction_router)

@app.get("/")
def main():
    return {
        "status": "success",
        "message": "Welcome to the Transaction API",
        "JWT_SECRET": os.getenv("JWT_SECRET")
    }