from sqlalchemy import inspect
from sqlalchemy.engine import Engine
from fastapi.testclient import TestClient


def test_api_and_database_fixtures_are_ready(
    client: TestClient, isolated_engine: Engine
) -> None:
    response = client.get("/openapi.json")

    assert response.status_code == 200
    assert "/transactions/prepare" in response.json()["paths"]
    assert {"transaction", "user", "used_transaction_jti"} <= set(
        inspect(isolated_engine).get_table_names()
    )
