"""Isolated test environment: temporary secret, in-memory database, no team data.

This module runs before the application is imported. ``DB_HOST`` is set to an
empty string so ``load_dotenv`` cannot pull a team database host from ``.env``;
the module-level engine therefore stays on SQLite and is never connected,
because every request uses the in-memory engine injected below.
"""
import os
import secrets

os.environ["DB_HOST"] = ""
os.environ["JWT_SECRET"] = secrets.token_urlsafe(48)

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.engine import Engine
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, create_engine

from index import app
from src.core.database import init_db


@pytest.fixture(autouse=True)
def isolated_secret(monkeypatch: pytest.MonkeyPatch) -> str:
    secret = secrets.token_urlsafe(48)
    monkeypatch.setenv("JWT_SECRET", secret)
    monkeypatch.delenv("TRANSACTION_MODE", raising=False)
    return secret


@pytest.fixture()
def db_engine() -> Engine:
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    init_db(engine)
    return engine


@pytest.fixture()
def client(db_engine: Engine):
    """TestClient without lifespan, so startup never touches a team database."""
    from src.Controller.TransactionController import get_transaction_session

    def override():
        with Session(db_engine) as session:
            yield session

    app.dependency_overrides[get_transaction_session] = override
    try:
        yield TestClient(app)
    finally:
        app.dependency_overrides.clear()
