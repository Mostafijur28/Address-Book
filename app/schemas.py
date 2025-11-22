from pydantic import BaseModel, constr, condecimal, validator
from datetime import datetime
from typing import Optional


class AddressBase(BaseModel):
    name: constr(min_length=1)
    street: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None

    latitude: condecimal(gt=-90, lt=90)
    longitude: condecimal(gt=-180, lt=180)

    @validator("latitude", "longitude", pre=True)
    def floatify(cls, v):
        return float(v)


class AddressCreate(AddressBase):
    pass


class AddressRead(AddressBase):
    id: int
    created_at: datetime


class AddressUpdate(BaseModel):
    name: Optional[constr(min_length=1)]
    street: Optional[str]
    city: Optional[str]
    country: Optional[str]
    latitude: Optional[float]
    longitude: Optional[float]

    @validator("latitude")
    def lat_range(cls, v):
        if v is None:
            return v
        if not (-90 < v < 90):
            raise ValueError("Invalid latitude")
        return v

    @validator("longitude")
    def lon_range(cls, v):
        if v is None:
            return v
        if not (-180 < v < 180):
            raise ValueError("Invalid longitude")
        return v
