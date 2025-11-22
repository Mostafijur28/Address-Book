from fastapi import APIRouter, Depends, Query
from sqlmodel import Session
import logging

from ..database import get_session
from ..schemas import AddressCreate, AddressRead, AddressUpdate
from ..crud import (
    create_address, get_address, update_address,
    delete_address, list_addresses, nearby_addresses,
)
from ..exceptions.custom_exceptions import (
    NotFoundException, BadRequestException
)

router = APIRouter(prefix="/addresses", tags=["Addresses"])
logger = logging.getLogger("router-addresses")

@router.get("", response_model=list[AddressRead])
def list_(limit: int = 100, session: Session = Depends(get_session)):
    logger.info("GET /addresses")
    try:
        return list_addresses(session, limit)
    except Exception as e:
        logger.error(f"Unexpected error in list: {e}")
        raise


@router.get("/nearby", response_model=list[AddressRead])
def nearby(
    lat: float = Query(...),
    lon: float = Query(...),
    radius_km: float = Query(5.0, gt=0.1),
    session: Session = Depends(get_session),
):
    logger.info(f"GET /addresses/nearby lat={lat}, lon={lon}, radius={radius_km}")
    try:
        return nearby_addresses(session, lat, lon, radius_km)

    except BadRequestException as e:
        logger.warning(f"Nearby validation error: {e.message}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error in nearby: {e}")
        raise

@router.post("", response_model=AddressRead)
def create(data: AddressCreate, session: Session = Depends(get_session)):
    logger.info("POST /addresses")
    try:
        return create_address(session, data)
    except BadRequestException as e:
        logger.warning(f"Create failed: {e.message}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error in create: {e}")
        raise


@router.get("/{address_id}", response_model=AddressRead)
def read(address_id: int, session: Session = Depends(get_session)):
    logger.info(f"GET /addresses/{address_id}")
    try:
        return get_address(session, address_id)
    except NotFoundException as e:
        logger.warning(f"Read failed: {e.message}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error in read: {e}")
        raise


@router.put("/{address_id}", response_model=AddressRead)
def update(address_id: int, data: AddressUpdate, session: Session = Depends(get_session)):
    logger.info(f"PUT /addresses/{address_id}")
    try:
        db_obj = get_address(session, address_id)
        return update_address(session, db_obj, data)

    except NotFoundException as e:
        logger.warning(f"Update failed: {e.message}")
        raise

    except BadRequestException as e:
        logger.warning(f"Invalid update data: {e.message}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error in update: {e}")
        raise


@router.delete("/{address_id}")
def delete(address_id: int, session: Session = Depends(get_session)):
    logger.info(f"DELETE /addresses/{address_id}")
    try:
        db_obj = get_address(session, address_id)
        delete_address(session, db_obj)
        return {"status": "deleted"}

    except NotFoundException as e:
        logger.warning(f"Delete failed: {e.message}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error in delete: {e}")
        raise


