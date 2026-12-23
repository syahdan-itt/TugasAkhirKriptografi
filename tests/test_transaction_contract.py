import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from index import app
from src.Requests.JWTTransactionRequest import JWTTransactionRequest
from src.Requests.TransactionRequest import TransactionRequest

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = {
    "sub": "rekening-001",
    "jti": "demo-0001",
    "iat": 1_800_000_000,
    "exp": 1_800_000_060,
    "amount": 10_000,
}


def test_transaction_payload_has_exactly_five_attributes() -> None:
    request = TransactionRequest.model_validate(SAMPLE)

    assert set(request.model_dump()) == {"sub", "jti", "iat", "exp", "amount"}


@pytest.mark.parametrize(
    "field,value",
    [
        ("amount", True),
        ("amount", 10_000.0),
        ("amount", "10000"),
        ("amount", 0),
        ("amount", 2_147_483_648),
        ("iat", "1800000000"),
        ("exp", 1_800_000_060.0),
    ],
)
def test_transaction_payload_rejects_invalid_types_and_bounds(
    field: str, value: object
) -> None:
    with pytest.raises(ValidationError):
        TransactionRequest.model_validate({**SAMPLE, field: value})


def test_transaction_payload_rejects_extra_fields_and_invalid_time_order() -> None:
    with pytest.raises(ValidationError):
        TransactionRequest.model_validate({**SAMPLE, "role": "admin"})
    with pytest.raises(ValidationError):
        TransactionRequest.model_validate({**SAMPLE, "iat": SAMPLE["exp"]})


def test_jwt_request_is_a_strict_json_wrapper() -> None:
    request = JWTTransactionRequest.model_validate(
        {"transaction": "<JWT compact>"}
    )

    assert request.transaction == "<JWT compact>"
    with pytest.raises(ValidationError):
        JWTTransactionRequest.model_validate(
            {"transaction": "token", "authorization": "Bearer token"}
        )


def test_openapi_exposes_only_the_two_transaction_routes() -> None:
    paths = app.openapi()["paths"]

    assert set(paths) == {"/", "/transaction-without-jwt", "/transaction"}
    for path in ("/transaction-without-jwt", "/transaction"):
        operation = paths[path]["post"]
        assert operation["requestBody"]["required"] is True
        assert not operation.get("parameters")


def test_request_examples_are_valid_json_for_their_contracts() -> None:
    plain = json.loads(
        (ROOT / "transaction-without-jwt.json").read_text(encoding="utf-8")
    )
    jwt_request = json.loads(
        (ROOT / "transaction-with-jwt.json").read_text(encoding="utf-8")
    )

    assert TransactionRequest.model_validate(plain).model_dump() == SAMPLE
    assert JWTTransactionRequest.model_validate(jwt_request).transaction


def test_contract_routes_do_not_return_false_success() -> None:
    client = TestClient(app)
    plain_response = client.post("/transaction-without-jwt", json=SAMPLE)
    jwt_response = client.post(
        "/transaction", json={"transaction": "<JWT compact>"}
    )

    assert plain_response.status_code == 501
    assert jwt_response.status_code == 501
    assert client.post(
        "/transaction-without-jwt", json={**SAMPLE, "amount": 10.5}
    ).status_code == 422
