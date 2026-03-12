from fastapi import APIRouter, HTTPException
from app.schemas import MapCompResponse, CompsOverviewResponse
from app.services.comp_service import get_overall_comps, get_all_map_comps, get_map_comps

router = APIRouter(prefix="/api/comps", tags=["comps"])


@router.get("", response_model=CompsOverviewResponse)
def read_comps():
    return {
        "overall_comps": get_overall_comps(top_n=10),
        "map_comps": get_all_map_comps(top_n=3),
    }


@router.get("/{map_name}", response_model=MapCompResponse)
def read_comps_for_map(map_name: str):
    result = get_map_comps(map_name, top_n=5)

    if not result:
        raise HTTPException(status_code=404, detail=f"Comp data for map '{map_name}' not found")

    return result