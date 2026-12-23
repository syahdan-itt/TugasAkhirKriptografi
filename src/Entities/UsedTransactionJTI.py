from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class UsedTransactionJTI(SQLModel, table=True):
    __tablename__ = "used_transaction_jti"

    jti: str = Field(primary_key=True, max_length=36)
    used_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
