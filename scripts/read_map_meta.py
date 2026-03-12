import json

FILE = "data/parsed_maps/masters_santiago_2026_map_meta.json"


def load_map_meta():
    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def top_agents_for_map(map_data, top_n=5):
    return sorted(
        map_data["agent_pick_rates"].items(),
        key=lambda x: x[1],
        reverse=True
    )[:top_n]


def sidedness_label(atk, defense):
    if atk >= 55:
        return "attack sided"
    if defense >= 55:
        return "defense sided"
    return "fairly balanced"


def main():
    data = load_map_meta()

    for row in data:
        if row["map"] == "ALL":
            continue

        top_agents = top_agents_for_map(row, 5)
        side = sidedness_label(row["atk_win_pct"], row["def_win_pct"])

        print(f"\n=== {row['map']} ===")
        print(f"Maps played: {row['maps_played']}")
        print(f"Map tendency: {side}")
        print("Meta picks:")

        for agent, pct in top_agents:
            print(f"  {agent}: {pct}%")

        top_names = ", ".join(agent for agent, _ in top_agents[:3])
        print(f"Summary: {row['map']} currently favors {top_names}.")
        

if __name__ == "__main__":
    main()