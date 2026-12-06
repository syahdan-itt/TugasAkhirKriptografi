from fastapi import FastAPI
from src.Controller.TransactionController import router as transaction_router

app = FastAPI()

app.include_router(transaction_router)

@app.get("")
def main():
    return {
        "status": "success",
        "message": "Welcome to the Transaction API"
    }