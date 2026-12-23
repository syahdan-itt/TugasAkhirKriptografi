from datetime import datetime, timezone

import pytest
from sqlalchemy import inspect
from sqlalchemy.dialects import mysql
from sqlalchemy.engine import Engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, create_engine

from src.Entities import Transaction, UsedTransactionJTI
from src.core.database import get_session, init_db


def _sqlite_engine() -> Engine:
    return create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )


def test_transaction_columns_use_mysql_compatible_types() -> None:
    columns = Transaction.__table__.c
    dialect = mysql.dialect()

    assert columns.sub.type.compile(dialect=dialect) == "VARCHAR(255)"
    assert columns.jti.type.compile(dialect=dialect) == "VARCHAR(36)"
    assert columns.iat.type.compile(dialect=dialect) == "BIGINT"
    assert columns.exp.type.compile(dialect=dialect) == "BIGINT"
    assert columns.amount.type.compile(dialect=dialect) == "INTEGER"


def test_fresh_database_round_trips_claims_and_rejects_duplicate_jti() -> None:
    engine = _sqlite_engine()
    init_db(engine)
    assert "user" not in inspect(engine).get_table_names()

    transaction = Transaction(
        sub="rekening-001",
        jti="txn-0001",
        iat=1_800_000_000,
        exp=1_800_000_060,
        amount=10_000,
    )
    with Session(engine) as session:
        session.add(transaction)
        session.commit()
        transaction_id = transaction.id

    with Session(engine) as session:
        stored = session.get(Transaction, transaction_id)
        assert stored is not None
        assert (
            stored.sub,
            stored.jti,
            stored.iat,
            stored.exp,
            stored.amount,
        ) == ("rekening-001", "txn-0001", 1_800_000_000, 1_800_000_060, 10_000)

        session.add(
            Transaction(
                sub="rekening-002",
                jti="txn-0001",
                iat=1_800_000_100,
                exp=1_800_000_160,
                amount=5_000,
            )
        )
        with pytest.raises(IntegrityError):
            session.commit()

    engine.dispose()


def test_legacy_rows_are_preserved_without_inventing_jwt_claims() -> None:
    engine = _sqlite_engine()
    with engine.begin() as connection:
        connection.exec_driver_sql(
            'CREATE TABLE "transaction" ('
            "id INTEGER PRIMARY KEY, sender VARCHAR(255), "
            "recipient VARCHAR(255), name VARCHAR(255), "
            "description VARCHAR(255), ammount INTEGER)"
        )
        connection.exec_driver_sql(
            'INSERT INTO "transaction" '
            "(id, sender, recipient, name, description, ammount) "
            "VALUES (1, 'old-sender', 'old-recipient', "
            "'legacy-name', 'legacy-description', 2500)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE user (id INTEGER PRIMARY KEY, username TEXT)"
        )
        connection.exec_driver_sql(
            "INSERT INTO user (id, username) VALUES (1, 'legacy-user')"
        )

    init_db(engine)

    table_names = set(inspect(engine).get_table_names())
    assert {"transaction", "user", "used_transaction_jti"} <= table_names
    columns = {
        column["name"] for column in inspect(engine).get_columns("transaction")
    }
    assert {"sub", "jti", "iat", "exp", "amount"} <= columns

    with Session(engine) as session:
        stored = session.get(Transaction, 1)
        assert stored is not None
        assert stored.amount == 2500
        assert stored.sub is None
        assert stored.jti is None
        assert stored.iat is None
        assert stored.exp is None

    with engine.connect() as connection:
        legacy = connection.exec_driver_sql(
            'SELECT sender, recipient, name, description FROM "transaction" '
            "WHERE id = 1"
        ).one()
        assert legacy == (
            "old-sender",
            "old-recipient",
            "legacy-name",
            "legacy-description",
        )
        assert connection.exec_driver_sql(
            "SELECT username FROM user WHERE id = 1"
        ).scalar_one() == "legacy-user"

    engine.dispose()


def test_jti_registry_rejects_reuse() -> None:
    engine = _sqlite_engine()
    init_db(engine)

    with Session(engine) as session:
        session.add(
            UsedTransactionJTI(
                jti="txn-0002",
                used_at=datetime.now(timezone.utc),
            )
        )
        session.commit()
        session.add(
            UsedTransactionJTI(
                jti="txn-0002",
                used_at=datetime.now(timezone.utc),
            )
        )
        with pytest.raises(IntegrityError):
            session.commit()

    engine.dispose()


def test_request_dependency_provides_a_fresh_session_per_request() -> None:
    first_generator = get_session()
    second_generator = get_session()
    first_session = next(first_generator)
    second_session = next(second_generator)

    try:
        assert first_session is not second_session
    finally:
        first_generator.close()
        second_generator.close()
