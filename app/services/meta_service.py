from app.services.data_loader import load_map_meta, load_comp_meta


def sidedness_label(atk, defense):
    diff = atk - defense

    if diff >= 8:
        return "strongly attack sided"
    if diff >= 4:
        return "slightly attack sided"
    if diff <= -8:
        return "strongly defense sided"
    if diff <= -4:
        return "slightly defense sided"
    return "fairly balanced"


def confidence_label(maps_played):
    if maps_played >= 8:
        return "high"
    if maps_played >= 5:
        return "medium"
    return "low"


def get_top_agents(agent_pick_rates, top_n=5):
    return sorted(
        agent_pick_rates.items(),
        key=lambda x: x[1],
        reverse=True
    )[:top_n]


def normalize_map_name(map_name: str) -> str:
    return map_name.strip().lower()


def get_overall_row():
    map_data = load_map_meta()

    for row in map_data:
        if row["map"] == "ALL":
            return row

    return None


def get_overview():
    overall = get_overall_row()
    comp_data = load_comp_meta()

    if not overall:
        return None

    top_agents = get_top_agents(overall["agent_pick_rates"], top_n=10)
    overall_comps = comp_data.get("overall_comps", [])[:5]

    return {
        "event": "Valorant Masters Santiago 2026",
        "maps_played": overall["maps_played"],
        "atk_win_pct": overall["atk_win_pct"],
        "def_win_pct": overall["def_win_pct"],
        "map_tendency": sidedness_label(overall["atk_win_pct"], overall["def_win_pct"]),
        "top_agents": [
            {"agent": agent, "pick_rate": pct}
            for agent, pct in top_agents
        ],
        "top_comps": overall_comps,
        "agent_pick_rates": overall["agent_pick_rates"],
    }


def get_all_maps():
    map_data = load_map_meta()
    comp_data = load_comp_meta()
    comp_lookup = comp_data.get("map_comps", {})

    results = []

    for row in map_data:
        if row["map"] == "ALL":
            continue

        top_agents = get_top_agents(row["agent_pick_rates"], top_n=5)
        top_comps = comp_lookup.get(row["map"], [])[:3]

        results.append({
            "map": row["map"],
            "maps_played": row["maps_played"],
            "confidence": confidence_label(row["maps_played"]),
            "atk_win_pct": row["atk_win_pct"],
            "def_win_pct": row["def_win_pct"],
            "map_tendency": sidedness_label(row["atk_win_pct"], row["def_win_pct"]),
            "top_agents": [
                {"agent": agent, "pick_rate": pct}
                for agent, pct in top_agents
            ],
            "top_comps": top_comps,
        })

    return results


def get_map_by_name(map_name: str):
    map_data = load_map_meta()
    comp_data = load_comp_meta()
    comp_lookup = comp_data.get("map_comps", {})

    wanted = normalize_map_name(map_name)

    for row in map_data:
        if row["map"] == "ALL":
            continue

        if normalize_map_name(row["map"]) != wanted:
            continue

        top_agents = get_top_agents(row["agent_pick_rates"], top_n=5)
        top_comps = comp_lookup.get(row["map"], [])[:3]

        return {
            "map": row["map"],
            "maps_played": row["maps_played"],
            "confidence": confidence_label(row["maps_played"]),
            "atk_win_pct": row["atk_win_pct"],
            "def_win_pct": row["def_win_pct"],
            "map_tendency": sidedness_label(row["atk_win_pct"], row["def_win_pct"]),
            "top_agents": [
                {"agent": agent, "pick_rate": pct}
                for agent, pct in top_agents
            ],
            "top_comps": top_comps,
            "agent_pick_rates": row["agent_pick_rates"],
        }

    return None