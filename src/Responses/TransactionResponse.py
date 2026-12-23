from typing import Literal

from pydantic import BaseModel

from src.Requests.TransactionRequest import TransactionRequest


class TransactionAccepted(BaseModel):
    """Identical success body for A and B; never contains the raw JWT."""

    status: Literal["accepted"] = "accepted"
    transaction: TransactionRequest
