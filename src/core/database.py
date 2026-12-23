import os

from sqlalchemy import URL, event
from sqlmodel import SQLModel, create_engine
from dotenv import load_dotenv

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
    def _set_sqlite_pragma(db_api_connection, _):
        cur = db_api_connection.cursor()
        cur.execute("PRAGMA foreign_keys=ON")
        cur.close()

def init_db():
    import src.Entities
    SQLModel.metadata.create_all(bind=engine)