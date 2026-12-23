import secrets
from collections.abc import Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy.engine import Engine
from sqlalchemy.pool import StaticPool
from sqlmodel import SQLModel, Session, create_engine

import src.Entities
from src.Controller.AuthController import profile_router, router as auth_router
from src.Controller.TransactionController import router as transaction_router
from src.core.database import get_session


@pytest.fixture
def isolated_engine() -> Iterator[Engine]:
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    try:
        yield engine
    finally:
        SQLModel.metadata.drop_all(engine)
        engine.dispose()


@pytest.fixture
def client(
    isolated_engine: Engine, monkeypatch: pytest.MonkeyPatch
) -> Iterator[TestClient]:
    monkeypatch.setenv("JWT_SECRET", secrets.token_hex(32))
    app = FastAPI()
    app.include_router(auth_router)
    app.include_router(profile_router)
    app.include_router(transaction_router)

    def get_test_session() -> Iterator[Session]:
        with Session(isolated_engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    with TestClient(app, raise_server_exceptions=False) as test_client:
        yield test_client
