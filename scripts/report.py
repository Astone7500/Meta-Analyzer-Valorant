import json
from pathlib import Path

MAP_META_FILE = "data/parsed_maps/masters_santiago_2026_map_meta.json"
COMP_META_FILE = "data/parsed_maps/masters_santiago_2026_comp_meta.json"


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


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


def get_sorted_agents(agent_pick_rates):
    return sorted(
        agent_pick_rates.items(),
        key=lambda x: x[1],
        reverse=True
    )


def get_top_agents(agent_pick_rates, top_n=5):
    return get_sorted_agents(agent_pick_rates)[:top_n]


def tier_from_pick_rate(pct):
    if pct >= 70:
        return "S"
    if pct >= 50:
        return "A"
    if pct >= 30:
        return "B"
    if pct > 0:
        return "C"
    return None


def build_tier_groups(agent_pick_rates):
    tiers = {"S": [], "A": [], "B": [], "C": []}

    for agent, pct in get_sorted_agents(agent_pick_rates):
        tier = tier_from_pick_rate(pct)
        if tier:
            tiers[tier].append((agent, pct))

    return tiers


def format_tier_lines(agent_pick_rates):
    tiers = build_tier_groups(agent_pick_rates)
    lines = []

    for tier_name in ["S", "A", "B", "C"]:
        agents = tiers[tier_name]
        if not agents:
            continue
        line = ", ".join(f"{agent} ({pct}%)" for agent, pct in agents)
        lines.append(f"  {tier_name} tier: {line}")

    return lines


def print_big_header(title):
    width = 78
    print("\n" + "═" * width)
    print(title.center(width))
    print("═" * width)


def print_small_header(title):
    width = 78
    print("\n" + "─" * width)
    print(title)
    print("─" * width)


def print_ranked_agents(agents, label="Top agents"):
    print(label + ":")
    for i, (agent, pct) in enumerate(agents, start=1):
        print(f"  {i}. {agent:<12} {pct}%")
    print()


def print_ranked_comps(comps, label="Top comps", top_n=3):
    print(label + ":")
    if not comps:
        print("  No comp data found.\n")
        return

    for i, item in enumerate(comps[:top_n], start=1):
        print(f"  {i}. {item['comp']}  [{item['count']}]")
    print()


def print_tier_block(agent_pick_rates):
    print("Tier list:")
    for line in format_tier_lines(agent_pick_rates):
        print(line)
    print()


def get_overall_row(map_data):
    for row in map_data:
        if row["map"] == "ALL":
            return row
    return None


def print_overall_meta(map_data, comp_data):
    overall = get_overall_row(map_data)
    if not overall:
        print("No overall meta row found.")
        return

    print_big_header("OVERALL PRO META")

    print(f"Maps played   : {overall['maps_played']}")
    print(f"ATK win rate  : {overall['atk_win_pct']}%")
    print(f"DEF win rate  : {overall['def_win_pct']}%")
    print(f"Map tendency  : {sidedness_label(overall['atk_win_pct'], overall['def_win_pct'])}")
    print()

    top_agents = get_top_agents(overall["agent_pick_rates"], top_n=10)
    print_ranked_agents(top_agents, label="Top 10 overall agents")
    print_tier_block(overall["agent_pick_rates"])

    overall_comps = comp_data.get("overall_comps", [])
    print_ranked_comps(overall_comps, label="Top 5 overall comps", top_n=5)


def print_map_meta(map_data, comp_data):
    comp_lookup = comp_data.get("map_comps", {})
    map_rows = [row for row in map_data if row["map"] != "ALL"]

    print_big_header("MAP META REPORT")

    for row in map_rows:
        map_name = row["map"]
        top_agents = get_top_agents(row["agent_pick_rates"], top_n=5)
        map_comps = comp_lookup.get(map_name, [])
        summary_agents = ", ".join(agent for agent, _ in top_agents[:3])

        print_small_header(map_name.upper())

        print(f"Maps played   : {row['maps_played']}")
        print(f"Confidence    : {confidence_label(row['maps_played'])}")
        print(f"ATK win rate  : {row['atk_win_pct']}%")
        print(f"DEF win rate  : {row['def_win_pct']}%")
        print(f"Map tendency  : {sidedness_label(row['atk_win_pct'], row['def_win_pct'])}")
        print()

        print_ranked_agents(top_agents, label="Top 5 meta picks")
        print_tier_block(row["agent_pick_rates"])
        print_ranked_comps(map_comps, label="Top 3 comps", top_n=3)

        if map_comps:
            top_comp = map_comps[0]["comp"]
        else:
            top_comp = "No comp data"

        print("Quick read:")
        print(f"  {map_name} currently favors {summary_agents}.")
        print(f"  Most common comp: {top_comp}.")
        print()


def main():
    if not Path(MAP_META_FILE).exists():
        print(f"Missing file: {MAP_META_FILE}")
        print("Run parse_map_page.py first.")
        return

    if not Path(COMP_META_FILE).exists():
        print(f"Missing file: {COMP_META_FILE}")
        print("Run parse_comps_page.py first.")
        return

    map_data = load_json(MAP_META_FILE)
    comp_data = load_json(COMP_META_FILE)

    print_overall_meta(map_data, comp_data)
    print_map_meta(map_data, comp_data)


if __name__ == "__main__":
    main()