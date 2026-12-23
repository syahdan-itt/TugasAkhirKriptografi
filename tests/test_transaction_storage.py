import os
from concurrent.futures import ThreadPoolExecutor

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event, func
from sqlalchemy.exc import OperationalError
from sqlmodel import Session, create_engine, select

from index import app
from src.Controller.TransactionController import get_transaction_session
from src.core.database import init_db
from src.Entities import Transaction, UsedTransactionJTI
from src.Requests.TransactionRequest import TransactionRequest
from src.Services.TransactionService import TransactionRejected, store_transaction
from tests.factories import make_pair, make_payload

URL = "/transaction"


def counts(engine) -> tuple[int, int]:
    with Session(engine) as session:
        return (
            session.exec(select(func.count()).select_from(Transaction)).one(),
            session.exec(select(func.count()).select_from(UsedTransactionJTI)).one(),
        )


@pytest.fixture(params=["sqlite", "mysql"])
def storage_engine(request, tmp_path):
    """File-based SQLite for concurrency; MySQL only when a test URL is given."""
    if request.param == "sqlite":
        engine = create_engine(
            f"sqlite:///{tmp_path / 'storage.sqlite'}",
            connect_args={"check_same_thread": False, "timeout": 30},
        )
    else:
        url = os.environ.get("TEST_MYSQL_URL")
        if not url:
            pytest.skip("TEST_MYSQL_URL is not set (isolated MySQL not provided)")
        assert "test" in url.rsplit("/", 1)[-1], "refusing a non-test database name"
        engine = create_engine(url)
        from sqlmodel import SQLModel

        SQLModel.metadata.drop_all(engine)
    init_db(engine)
    yield engine
    engine.dispose()


def _client(engine) -> TestClient:
    def override():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_transaction_session] = override
    return TestClient(app, raise_server_exceptions=False)


def test_valid_transaction_is_stored_once_with_its_jti(storage_engine) -> None:
    payload, body = make_pair(amount=12_500)
    client = _client(storage_engine)
    try:
        assert client.post(URL, json=body).status_code == 200
    finally:
        app.dependency_overrides.clear()

    assert counts(storage_engine) == (1, 1)
    with Session(storage_engine) as session:
        stored = session.exec(select(Transaction)).one()
        assert {k: getattr(stored, k) for k in payload} == payload
        assert session.get(UsedTransactionJTI, payload["jti"]) is not None


def test_second_use_of_same_token_is_rejected_without_new_rows(storage_engine) -> None:
    _, body = make_pair()
    client = _client(storage_engine)
    try:
        first = client.post(URL, json=body)
        second = client.post(URL, json=body)
    finally:
        app.dependency_overrides.clear()

    assert first.status_code == 200
    assert second.status_code == 422
    assert second.json()["category"] == "jti_reused"
    assert counts(storage_engine) == (1, 1)


def test_concurrent_submissions_store_exactly_one(storage_engine) -> None:
    transaction = TransactionRequest.model_validate(make_payload())

    def attempt(_: int) -> str:
        with Session(storage_engine) as session:
            try:
                store_transaction(session, transaction)
                return "stored"
            except TransactionRejected as exc:
                return exc.category

    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(attempt, range(8)))

    assert results.count("stored") == 1
    assert results.count("jti_reused") == 7
    assert counts(storage_engine) == (1, 1)


def test_write_failure_leaves_both_tables_unchanged(storage_engine) -> None:
    transaction = TransactionRequest.model_validate(make_payload())

    def fail_second_insert(conn, cursor, statement, *_):
        if statement.startswith("INSERT INTO used_transaction_jti"):
            raise OperationalError(statement, {}, Exception("simulated write failure"))

    event.listen(storage_engine, "before_cursor_execute", fail_second_insert)
    try:
        with Session(storage_engine) as session:
            with pytest.raises(OperationalError):
                store_transaction(session, transaction)
    finally:
        event.remove(storage_engine, "before_cursor_execute", fail_second_insert)

    assert counts(storage_engine) == (0, 0)


def test_failed_write_returns_500_and_a_retry_can_still_succeed(storage_engine) -> None:
    _, body = make_pair()
    client = _client(storage_engine)

    def fail_second_insert(conn, cursor, statement, *_):
        if statement.startswith("INSERT INTO used_transaction_jti"):
            raise OperationalError(statement, {}, Exception("simulated write failure"))

    event.listen(storage_engine, "before_cursor_execute", fail_second_insert)
    try:
        failed = client.post(URL, json=body)
    finally:
        event.remove(storage_engine, "before_cursor_execute", fail_second_insert)
    try:
        retry = client.post(URL, json=body)
    finally:
        app.dependency_overrides.clear()

    assert failed.status_code == 500
    assert retry.status_code == 200
    assert counts(storage_engine) == (1, 1)


def test_plain_path_a_never_writes(storage_engine) -> None:
    client = _client(storage_engine)
    try:
        assert client.post("/transaction-without-jwt", json=make_payload()).status_code == 200
    finally:
        app.dependency_overrides.clear()

    assert counts(storage_engine) == (0, 0)


def test_rejected_requests_write_nothing(storage_engine) -> None:
    client = _client(storage_engine)
    try:
        client.post(URL, json={"transaction": "bukan-jwt"})
        client.post(URL, json={})
    finally:
        app.dependency_overrides.clear()

    assert counts(storage_engine) == (0, 0)
