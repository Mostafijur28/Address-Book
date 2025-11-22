from fastapi import FastAPI
from .database import create_db_and_tables
from .routers.addresses import router as address_router
from .core.logging_config import setup_logging

from .exceptions.handlers import (
    not_found_exception_handler,
    bad_request_exception_handler,
    global_exception_handler
)
from .exceptions.custom_exceptions import (
    NotFoundException,
    BadRequestException,
)

setup_logging()
app = FastAPI(title="Address Book API", version="1.0.1")


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


# Register exception handlers
app.add_exception_handler(NotFoundException, not_found_exception_handler)
app.add_exception_handler(BadRequestException, bad_request_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)

# Include routers
app.include_router(address_router)
