import os
from collections.abc import Iterator

from dotenv import load_dotenv
from sqlalchemy import (
    BigInteger,
    Index,
    Integer,
    String,
    URL,
    event,
    inspect,
    update,
)
from sqlalchemy.engine import Engine
from sqlmodel import MetaData, Session, SQLModel, Table, create_engine

load_dotenv()

if os.getenv("DB_HOST"):
    database_url = URL.create(
        "mysql+pymysql",
        username=os.getenv("DB_USER", "transaction_user"),
        password=os.getenv("DB_PASSWORD", ""),
        host=os.environ["DB_HOST"],
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME", "transaction_db"),
    )
    engine = create_engine(database_url, echo=False)
else:
    engine = create_engine(
        "sqlite:///app.sqlite",
        echo=False,
        connect_args={"check_same_thread": False},
    )

if engine.dialect.name == "sqlite":

    @event.listens_for(engine, "connect")
    def _set_sqlite_pragma(db_api_connection: object, _: object) -> None:
        cursor = db_api_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()


def migrate_transaction_columns(target_engine: Engine) -> None:
    inspector = inspect(target_engine)
    if "transaction" not in inspector.get_table_names():
        return

    existing_columns = {
        column["name"] for column in inspector.get_columns("transaction")
    }
    new_columns = {
        "sub": String(255),
        "jti": String(36),
        "iat": BigInteger(),
        "exp": BigInteger(),
        "amount": Integer(),
    }
    quote = target_engine.dialect.identifier_preparer.quote

    with target_engine.begin() as connection:
        for column_name, column_type in new_columns.items():
            if column_name not in existing_columns:
                type_name = column_type.compile(dialect=connection.dialect)
                connection.exec_driver_sql(
                    f"ALTER TABLE {quote('transaction')} "
                    f"ADD COLUMN {quote(column_name)} {type_name}"
                )

        table = Table("transaction", MetaData(), autoload_with=connection)
        if "ammount" in table.c:
            connection.execute(
                update(table)
                .where(table.c.amount.is_(None))
                .where(table.c.ammount.is_not(None))
                .values(amount=table.c.ammount)
            )

    has_unique_jti = any(
        index.get("unique") and index.get("column_names") == ["jti"]
        for index in inspect(target_engine).get_indexes("transaction")
    )
    if not has_unique_jti:
        transaction_table = Table(
            "transaction", MetaData(), autoload_with=target_engine
        )
        Index(
            "uq_transaction_jti",
            transaction_table.c.jti,
            unique=True,
        ).create(target_engine, checkfirst=True)


def init_db(target_engine: Engine | None = None) -> None:
    import src.Entities

    database_engine = target_engine or engine
    SQLModel.metadata.create_all(bind=database_engine)
    migrate_transaction_columns(database_engine)


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session
