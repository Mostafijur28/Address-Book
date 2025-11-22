from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional


class Address(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str

    street: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None

    latitude: float
    longitude: float

    created_at: datetime = Field(default_factory=datetime.utcnow)
