from datetime import datetime, timezone

import jwt
from sqlalchemy import inspect

from src.core import database
from src.Requests.TransactionRequest import TransactionRequest
from src.Services.Cryptograph.JWTService import verify_transaction_token
from tests.factories import make_pair, make_payload, next_jti, sign

FIXED_NOW = datetime.now(timezone.utc).replace(microsecond=0)


def test_default_engine_is_not_the_team_database() -> None:
    assert database.engine.dialect.name == "sqlite"


def test_isolated_engine_has_transaction_tables_only(db_engine) -> None:
    tables = set(inspect(db_engine).get_table_names())

    assert {"transaction", "used_transaction_jti"} <= tables
    assert "user" not in tables


def test_secret_is_temporary_and_never_the_example_value(isolated_secret) -> None:
    assert len(isolated_secret.encode()) >= 32
    assert "replace-with" not in isolated_secret


def test_payload_is_repeatable_with_controlled_time() -> None:
    first = make_payload(now=FIXED_NOW, jti="fixed-1")
    second = make_payload(now=FIXED_NOW, jti="fixed-1")

    assert first == second
    assert first["exp"] - first["iat"] == 60
    assert set(first) == {"sub", "jti", "iat", "exp", "amount"}


def test_each_independent_transaction_gets_a_fresh_jti() -> None:
    assert len({next_jti() for _ in range(50)}) == 50
    assert make_payload()["jti"] != make_payload()["jti"]


def test_a_and_b_bodies_carry_the_same_logical_transaction() -> None:
    plain, wrapped = make_pair(now=FIXED_NOW, amount=12_345)

    claims = jwt.decode(wrapped["transaction"], options={"verify_signature": False})
    verified = verify_transaction_token(wrapped["transaction"])

    assert claims == plain
    assert verified == TransactionRequest.model_validate(plain)
    assert set(wrapped) == {"transaction"}


def test_sign_uses_the_environment_secret() -> None:
    token = sign(make_payload())

    assert verify_transaction_token(token).amount == 10_000
