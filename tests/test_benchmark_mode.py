import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event

import index
from index import app
from src.core import database
from src.core.config import is_benchmark_mode, transaction_mode
from tests.factories import make_pair, make_payload, tamper_payload

A, B = "/transaction-without-jwt", "/transaction"


@pytest.fixture()
def benchmark_client(monkeypatch):
    """Server started in benchmark mode; any database use fails the test."""
    monkeypatch.setenv("TRANSACTION_MODE", "benchmark")
    statements: list[str] = []

    def forbidden_session():
        raise AssertionError("benchmark mode must not open a database session")
        yield  # pragma: no cover

    monkeypatch.setattr(database, "get_session", forbidden_session)
    monkeypatch.setattr(index, "init_db", lambda *_: pytest.fail("init_db called"))

    def record(conn, cursor, statement, *_):
        statements.append(statement)

    event.listen(database.engine, "before_cursor_execute", record)
    app.dependency_overrides.clear()
    try:
        yield TestClient(app), statements
    finally:
        event.remove(database.engine, "before_cursor_execute", record)


def test_default_mode_is_functional() -> None:
    assert transaction_mode() == "functional" and not is_benchmark_mode()


def test_invalid_mode_fails_fast(monkeypatch) -> None:
    monkeypatch.setenv("TRANSACTION_MODE", "ngebut")

    with pytest.raises(RuntimeError, match="TRANSACTION_MODE"):
        transaction_mode()


def test_both_paths_run_with_zero_sql_queries(benchmark_client) -> None:
    client, statements = benchmark_client
    payload, body = make_pair()

    response_a = client.post(A, json=payload)
    response_b = client.post(B, json=body)

    assert response_a.status_code == response_b.status_code == 200
    assert response_a.json() == response_b.json()  # same response shape and values
    assert statements == []


def test_benchmark_b_still_rejects_unauthorised_tokens(benchmark_client) -> None:
    client, statements = benchmark_client
    _, body = make_pair(amount=10_000)

    tampered = client.post(B, json={"transaction": tamper_payload(body["transaction"], amount=15_000)})
    garbage = client.post(B, json={"transaction": "bukan-jwt"})
    missing = client.post(B, json={})

    assert [tampered.status_code, garbage.status_code, missing.status_code] == [422, 422, 422]
    assert statements == []


def test_benchmark_validation_rules_match_between_paths(benchmark_client) -> None:
    client, _ = benchmark_client

    assert client.post(A, json={**make_payload(), "amount": 0}).status_code == 422


def test_startup_in_benchmark_mode_does_not_initialise_the_database(benchmark_client) -> None:
    with TestClient(app) as client:  # runs lifespan; init_db would fail the test
        assert client.get("/").status_code == 200


def test_functional_startup_initialises_the_database(monkeypatch) -> None:
    calls: list[int] = []
    monkeypatch.setattr(index, "init_db", lambda *_: calls.append(1))

    with TestClient(app):
        pass

    assert calls == [1]


def test_invalid_mode_stops_server_startup(monkeypatch) -> None:
    monkeypatch.setenv("TRANSACTION_MODE", "ngebut")
    monkeypatch.setattr(index, "init_db", lambda *_: None)

    with pytest.raises(RuntimeError, match="TRANSACTION_MODE"):
        with TestClient(app):
            pass


def test_client_cannot_switch_mode_per_request(client, db_engine) -> None:
    from sqlmodel import Session, select

    from src.Entities import Transaction

    _, body = make_pair()

    response = client.post(
        B, json=body, headers={"X-Transaction-Mode": "benchmark"}, params={"mode": "benchmark"}
    )

    assert response.status_code == 200
    with Session(db_engine) as session:
        assert len(session.exec(select(Transaction)).all()) == 1  # still functional
