from pydantic import BaseModel
from typing import List, Dict, Optional

class MapCompResponse(BaseModel):
    map: str
    top_comps: List[TopComp]


class TopAgent(BaseModel):
    agent: str
    pick_rate: int


class TopComp(BaseModel):
    comp: str
    count: int


class OverviewResponse(BaseModel):
    event: str
    maps_played: int
    atk_win_pct: int
    def_win_pct: int
    map_tendency: str
    top_agents: List[TopAgent]
    top_comps: List[TopComp]
    agent_pick_rates: Dict[str, int]


class MapMetaResponse(BaseModel):
    map: str
    maps_played: int
    confidence: str
    atk_win_pct: int
    def_win_pct: int
    map_tendency: str
    top_agents: List[TopAgent]
    top_comps: List[TopComp]
    agent_pick_rates: Optional[Dict[str, int]] = None


class CompsOverviewResponse(BaseModel):
    overall_comps: List[TopComp]
    map_comps: Dict[str, List[TopComp]]