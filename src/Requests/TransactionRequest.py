from pydantic import BaseModel, ConfigDict, Field


class TransactionRequest(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "sender": "rekening-001",
                    "recipient": "rekening-002",
                    "amount": 10000,
                }
            ]
        }
    )

    sender: str = Field(min_length=1)
    recipient: str = Field(min_length=1)
    amount: int = Field(strict=True, gt=0, description="Nominal rupiah bulat")


class TransactionPrepareResponse(BaseModel):
    transaction_token: str
    expires_in: int


class TransactionCreateResponse(BaseModel):
    status: str
    transaction_id: int
