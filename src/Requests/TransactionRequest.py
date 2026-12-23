from pydantic import BaseModel, ConfigDict, Field, model_validator

MAX_TRANSACTION_AMOUNT = 2_147_483_647
TRANSACTION_EXAMPLE = {
    "sub": "rekening-001",
    "jti": "demo-0001",
    "iat": 1_800_000_000,
    "exp": 1_800_000_060,
    "amount": 10_000,
}


class TransactionRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={"examples": [TRANSACTION_EXAMPLE]},
    )

    sub: str = Field(min_length=1, max_length=255)
    jti: str = Field(min_length=1, max_length=36)
    iat: int = Field(strict=True, ge=0, description="Unix time in UTC seconds")
    exp: int = Field(strict=True, gt=0, description="Unix time in UTC seconds")
    amount: int = Field(
        strict=True,
        ge=1,
        le=MAX_TRANSACTION_AMOUNT,
        description="Integer rupiah amount",
    )

    @model_validator(mode="after")
    def validate_time_order(self) -> "TransactionRequest":
        if self.iat >= self.exp:
            raise ValueError("iat must be earlier than exp")
        return self
