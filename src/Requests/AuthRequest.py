from pydantic import BaseModel, Field, SecretStr


class RegisterRequest(BaseModel):
    username: str = Field(min_length=3, max_length=50, pattern=r"^[A-Za-z0-9_.-]+$")
    password: SecretStr = Field(min_length=8)


class LoginRequest(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: SecretStr
