const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL || "http://127.0.0.1:8000";

export async function fetchJson<T>(path: string): Promise<T> {
  const res = await fetch(`${API_BASE_URL}${path}`, {
    cache: "no-store",
  });

  if (!res.ok) {
    throw new Error(`Request failed: ${res.status} ${res.statusText}`);
  }

  return res.json();
}

export type TopAgent = {
  agent: string;
  pick_rate: number;
};

export type TopComp = {
  comp: string;
  count: number;
};

export type OverviewResponse = {
  event: string;
  maps_played: number;
  atk_win_pct: number;
  def_win_pct: number;
  map_tendency: string;
  top_agents: TopAgent[];
  top_comps: TopComp[];
  agent_pick_rates: Record<string, number>;
};

export type MapMetaResponse = {
  map: string;
  maps_played: number;
  confidence: string;
  atk_win_pct: number;
  def_win_pct: number;
  map_tendency: string;
  top_agents: TopAgent[];
  top_comps: TopComp[];
  agent_pick_rates?: Record<string, number>;
};

export async function getOverview() {
  return fetchJson<OverviewResponse>("/api/overview");
}

export async function getMaps() {
  return fetchJson<MapMetaResponse[]>("/api/maps");
}

export async function getMap(mapName: string) {
  return fetchJson<MapMetaResponse>(
    `/api/maps/${encodeURIComponent(mapName)}`
  );
}