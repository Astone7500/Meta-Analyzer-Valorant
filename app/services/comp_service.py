from app.services.data_loader import load_comp_meta


def normalize_map_name(map_name: str) -> str:
    return map_name.strip().lower()


def get_overall_comps(top_n=10):
    comp_data = load_comp_meta()
    return comp_data.get("overall_comps", [])[:top_n]


def get_all_map_comps(top_n=3):
    comp_data = load_comp_meta()
    map_comps = comp_data.get("map_comps", {})

    results = {}
    for map_name, comps in map_comps.items():
        results[map_name] = comps[:top_n]

    return results


def get_map_comps(map_name: str, top_n=5):
    comp_data = load_comp_meta()
    map_comps = comp_data.get("map_comps", {})
    wanted = normalize_map_name(map_name)

    for existing_map_name, comps in map_comps.items():
        if normalize_map_name(existing_map_name) == wanted:
            return {
                "map": existing_map_name,
                "top_comps": comps[:top_n]
            }

    return None