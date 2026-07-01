from typing import Optional
from sqlmodel import SQLModel, Field


class URL(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    code: str
    target: str
    hits: int = 0
