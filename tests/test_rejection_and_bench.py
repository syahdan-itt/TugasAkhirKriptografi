import logging

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event

from index import app
from src.core.database import engine
from src.Requests.TransactionRequest import TransactionRequest
from src.Services.BenchService import canonical_hash
from src.Services.Cryptograph.JWTService import (
    create_access_token,
    create_transaction_token,
)

BODY = {"sender": "rekening-001", "recipient": "rekening-002", "amount": 10000}
SECRET_VALUE = "RAHASIA-SINTETIS-123"


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def queries():
    seen = []

    def _count(*args):
        seen.append(args[2])

    event.listen(engine, "before_cursor_execute", _count)
    yield seen
    event.remove(engine, "before_cursor_execute", _count)


def tokens(body=BODY):
    h = canonical_hash(TransactionRequest(**body))
    return create_access_token("user-1", "user"), create_transaction_token(h)


def test_a_baseline(client, queries):
    r = client.post("/bench/baseline", json=BODY)
    assert r.status_code == 200 and r.json()["scenario"] == "A"
    assert queries == []


def test_b_jwt(client, queries):
    access, _ = tokens()
    r = client.post("/bench/jwt", json=BODY, headers={"Authorization": f"Bearer {access}"})
    assert r.status_code == 200 and r.json()["scenario"] == "B"
    assert client.post("/bench/jwt", json=BODY).status_code == 401
    assert queries == []


def test_c_jwt_hash(client, queries):
    access, tx = tokens()
    h = {"Authorization": f"Bearer {access}", "X-Transaction-Token": tx}
    assert client.post("/bench/jwt-hash", json=BODY, headers=h).json()["scenario"] == "C"
    r = client.post("/bench/jwt-hash", json={**BODY, "amount": 1}, headers=h)
    assert r.status_code == 400
    assert queries == []


def test_c_allows_repeat_of_same_token(client):
    access, tx = tokens()
    h = {"Authorization": f"Bearer {access}", "X-Transaction-Token": tx}
    assert all(client.post("/bench/jwt-hash", json=BODY, headers=h).status_code == 200 for _ in range(3))


def test_rejections_logged_with_category(client, caplog):
    access, tx = tokens()
    with caplog.at_level(logging.WARNING, logger="jeson.rejection"):
        client.post("/bench/jwt", json=BODY, headers={"Authorization": "Bearer abc." + SECRET_VALUE})
        client.post("/bench/baseline", json={**BODY, "amount": "x", "note": SECRET_VALUE})
        client.post(
            "/bench/jwt-hash",
            json={**BODY, "amount": 5},
            headers={"Authorization": f"Bearer {access}", "X-Transaction-Token": tx},
        )
    text = caplog.text
    assert "endpoint=POST /bench/jwt status=401 category=token_invalid" in text
    assert "status=422 category=validation_failed" in text
    assert "status=400 category=hash_mismatch" in text
    for secret in (SECRET_VALUE, access, tx, "10000"):
        assert secret not in text


def test_k6_canonical_string_matches_service():
    import hashlib
    import re
    from pathlib import Path

    js = Path("benchmark/k6-bench.js").read_text(encoding="utf-8")
    canonical = re.search(r"const CANONICAL = '(.+)';", js).group(1)
    assert hashlib.sha256(canonical.encode()).hexdigest() == canonical_hash(TransactionRequest(**BODY))
