from sqlalchemy import BigInteger, Index
from sqlmodel import Field, SQLModel


class Transaction(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    # Nullable fields preserve legacy rows whose JWT claims are unknown.
    sub: str | None = Field(default=None, max_length=255)
    jti: str | None = Field(default=None, max_length=36)
    iat: int | None = Field(default=None, sa_type=BigInteger)
    exp: int | None = Field(default=None, sa_type=BigInteger)
    amount: int | None = Field(default=None)

    __table_args__ = (Index("uq_transaction_jti", "jti", unique=True),)
