from fastapi import APIRouter, HTTPException
from app.schemas import OverviewResponse
from app.services.meta_service import get_overview

router = APIRouter(prefix="/api/overview", tags=["overview"])


@router.get("", response_model=OverviewResponse)
def read_overview():
    result = get_overview()

    if not result:
        raise HTTPException(status_code=404, detail="Overview data not found")

    return result