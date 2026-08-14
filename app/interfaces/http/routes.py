from fastapi import APIRouter

from app.interfaces.http.controllers.extraction_controller import (
    router as extraction_router,
)


router = APIRouter()

router.include_router(
    extraction_router,
    prefix="/api/v1",
)