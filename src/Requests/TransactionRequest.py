from  pydantic import BaseModel, Field, field_validator, model_validator, AwareDatetime, StringConstraints

class TransactionWitoutJWTRequest(BaseModel):
    sub: StringConstraints = Field(..., description="Subject of the transaction")
    jti: StringConstraints = Field(..., description="ID for JWT")
    iat: AwareDatetime
    exp: AwareDatetime
    amount: int