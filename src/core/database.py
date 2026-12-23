import os
from collections.abc import Iterator

from dotenv import load_dotenv
from sqlalchemy import Integer, String, URL, event, inspect, update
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
        "sender": String(255),
        "recipient": String(255),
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
        for current, legacy in (
            ("sender", "name"),
            ("recipient", "description"),
            ("amount", "ammount"),
        ):
            if current in table.c and legacy in table.c:
                connection.execute(
                    update(table)
                    .where(table.c[current].is_(None))
                    .values({current: table.c[legacy]})
                )


def init_db(target_engine: Engine | None = None) -> None:
    import src.Entities

    database_engine = target_engine or engine
    SQLModel.metadata.create_all(bind=database_engine)
    migrate_transaction_columns(database_engine)


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session
