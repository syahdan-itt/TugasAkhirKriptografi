from pydantic import BaseModel

class JWTTransactionRequest(BaseModel):
    transaction: str