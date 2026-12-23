from typing import NoReturn

from src.Requests.TransactionRequest import TransactionRequest


def prepare_transaction(
    transaction: TransactionRequest, authorization: str
) -> NoReturn:
    raise NotImplementedError(
        "Transaction preparation is not implemented yet."
    )


def save_transaction(
    transaction: TransactionRequest,
    authorization: str,
    transaction_token: str,
) -> NoReturn:
    raise NotImplementedError(
        "Transaction verification and persistence are not implemented yet."
    )
