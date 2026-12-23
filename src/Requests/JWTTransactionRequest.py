from pydantic import BaseModel, ConfigDict, Field


class JWTTransactionRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "examples": [{"transaction": "<JWT compact hasil generator lokal>"}]
        },
    )

    transaction: str = Field(min_length=1, description="Signed compact JWT")
