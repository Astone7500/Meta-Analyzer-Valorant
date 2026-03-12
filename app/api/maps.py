from fastapi import APIRouter, HTTPException
from app.schemas import MapMetaResponse
from app.services.meta_service import get_all_maps, get_map_by_name

router = APIRouter(prefix="/api/maps", tags=["maps"])


@router.get("", response_model=list[MapMetaResponse])
def read_all_maps():
    return get_all_maps()


@router.get("/{map_name}", response_model=MapMetaResponse)
def read_one_map(map_name: str):
    result = get_map_by_name(map_name)

    if not result:
        raise HTTPException(status_code=404, detail=f"Map '{map_name}' not found")

    return result