from fastapi import APIRouter

from app.routes.transactions import router as transaction_router
from app.routes.dashboard import router as dashboard_router


router = APIRouter()


router.include_router(transaction_router)

router.include_router(dashboard_router)