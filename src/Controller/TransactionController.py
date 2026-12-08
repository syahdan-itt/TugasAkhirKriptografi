from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from src.Services.JSONService import *

router = APIRouter(prefix="/transaction", tags=["Transaction"])

@router.get("transaction")
def transaction(request: Request):
    return {
        
    }