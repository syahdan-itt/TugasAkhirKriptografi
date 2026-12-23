from typing import Optional
from sqlmodel import SQLModel, Field, Relationship, Session, create_engine, select

class Transaction(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: str
    ammount: int = Field(default=0)