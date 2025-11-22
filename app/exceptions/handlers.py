from fastapi import Request
from fastapi.responses import JSONResponse
from .custom_exceptions import NotFoundException, BadRequestException
import logging

logger = logging.getLogger("exception-handler")


async def not_found_exception_handler(request: Request, exc: NotFoundException):
    logger.warning(f"NotFound: {exc.message} | Path: {request.url}")
    return JSONResponse(
        status_code=404,
        content={"status": "error", "message": exc.message}
    )


async def bad_request_exception_handler(request: Request, exc: BadRequestException):
    logger.warning(f"BadRequest: {exc.message} | Path: {request.url}")
    return JSONResponse(
        status_code=400,
        content={"status": "error", "message": exc.message}
    )


async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled Error: {exc} | Path: {request.url}")
    return JSONResponse(
        status_code=500,
        content={"status": "error", "message": "Internal server error"}
    )
