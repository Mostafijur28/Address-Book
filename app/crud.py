from sqlmodel import Session, select
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
import logging

from .models import Address
from .schemas import AddressCreate, AddressUpdate
from .exceptions.custom_exceptions import (
    NotFoundException,
    BadRequestException
)
from .utils import haversine_km

logger = logging.getLogger("crud")


def create_address(session: Session, data: AddressCreate) -> Address:
    try:
        logger.info("Attempting to create address: %s", data.name)
        obj = Address(**data.dict())
        session.add(obj)
        session.commit()
        session.refresh(obj)
        return obj

    except IntegrityError as e:
        session.rollback()
        logger.error("IntegrityError during create: %s", str(e))
        raise BadRequestException("Invalid or duplicate data")

    except SQLAlchemyError as e:
        session.rollback()
        logger.error("Database error during create: %s", str(e))
        raise BadRequestException("Database error occurred")


def get_address(session: Session, address_id: int) -> Address:
    try:
        logger.info("Reading address id=%s", address_id)
        addr = session.get(Address, address_id)
        if not addr:
            logger.warning("Address id=%s not found", address_id)
            raise NotFoundException("Address not found")
        return addr

    except SQLAlchemyError as e:
        logger.error("DB error during read: %s", str(e))
        raise BadRequestException("Database error occurred")


def update_address(session: Session, db_obj: Address, data: AddressUpdate) -> Address:
    try:
        logger.info("Updating address id=%s", db_obj.id)
        update_data = data.dict(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_obj, key, value)

        session.add(db_obj)
        session.commit()
        session.refresh(db_obj)
        return db_obj

    except IntegrityError as e:
        session.rollback()
        logger.error("IntegrityError during update: %s", str(e))
        raise BadRequestException("Invalid update data")

    except SQLAlchemyError as e:
        session.rollback()
        logger.error("Database error during update: %s", str(e))
        raise BadRequestException("Database error occurred")


def delete_address(session: Session, db_obj: Address):
    try:
        logger.info("Deleting address id=%s", db_obj.id)
        session.delete(db_obj)
        session.commit()

    except SQLAlchemyError as e:
        session.rollback()
        logger.error("Database error during delete: %s", str(e))
        raise BadRequestException("Database error occurred")


def list_addresses(session: Session, limit: int = 100):
    try:
        logger.info("Listing addresses (limit=%s)", limit)
        return session.exec(select(Address).limit(limit)).all()

    except SQLAlchemyError as e:
        logger.error("Database error in list: %s", str(e))
        raise BadRequestException("Database error occurred")


def nearby_addresses(session: Session, lat: float, lon: float, radius: float):
    try:
        logger.info(
            "Nearby search lat=%s lon=%s radius=%s", lat, lon, radius
        )
        all_addrs = session.exec(select(Address)).all()

        result = [
            addr for addr in all_addrs
            if haversine_km(lat, lon, addr.latitude, addr.longitude) <= radius
        ]

        return sorted(
            result,
            key=lambda a: haversine_km(lat, lon, a.latitude, a.longitude)
        )

    except SQLAlchemyError as e:
        logger.error("Database error in nearby search: %s", str(e))
        raise BadRequestException("Database error occurred")
