from typing import Any

from sqlalchemy import event
from sqlmodel import Field, SQLModel


class Transaction(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    sender: str | None = Field(default=None, index=True)
    recipient: str | None = Field(default=None)
    amount: int | None = Field(default=None, ge=1)

    # Retain the old columns so existing databases remain readable during migration.
    name: str | None = Field(default=None)
    description: str | None = Field(default=None)
    ammount: int | None = Field(default=None)

@event.listens_for(Transaction, "before_insert")
def _populate_legacy_columns(
    _: Any, __: Any, target: Transaction
) -> None:
    target.name = target.name or target.sender
    target.description = target.description or target.recipient
    target.ammount = target.ammount if target.ammount is not None else target.amount
