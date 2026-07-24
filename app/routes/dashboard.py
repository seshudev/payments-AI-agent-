from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.dashboard_service import DashboardService



router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


service = DashboardService()



@router.get("/")
def get_dashboard(
    db: Session = Depends(get_db)
):

    return service.get_dashboard_stats(db)