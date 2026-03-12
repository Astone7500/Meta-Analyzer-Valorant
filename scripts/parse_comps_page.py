from pathlib import Path
from bs4 import BeautifulSoup
from collections import Counter
import json
import re

HTML_FILE = "data/map_pages/masters_santiago_2026_agents.html"
OUTPUT_FILE = "data/parsed_maps/masters_santiago_2026_comp_meta.json"

AGENT_ORDER = [
    "viper", "yoru", "omen", "sova", "neon", "astra", "waylay", "fade",
    "killjoy", "skye", "raze", "cypher", "harbor", "chamber", "tejo",
    "brimstone", "phoenix", "jett", "vyse", "iso", "kayo", "veto",
    "gekko", "breach", "clove", "deadlock", "reyna", "sage"
]


def load_html(path):
    return Path(path).read_text(encoding="utf-8")


def clean_text(text):
    return re.sub(r"\s+", " ", text).strip()


def extract_map_headers(rows):
    map_headers = []

    for i, row in enumerate(rows):
        text = clean_text(" ".join(row.stripped_strings))
        if row.name == "tr" and "pr-matrix" in " ".join(row.get("class", [])):
            continue

        # map header row usually starts with map letter + map name
        for map_name in ["Haven", "Split", "Abyss", "Pearl", "Breeze", "Bind", "Corrode"]:
            if map_name in text and len(row.find_all("th")) > 10:
                map_headers.append((i, map_name))

    return map_headers


def get_map_ranges(rows):
    """
    Find where each map comp table starts and ends.
    """
    map_ranges = []
    map_names = ["Haven", "Split", "Abyss", "Pearl", "Breeze", "Bind", "Corrode"]

    for i, row in enumerate(rows):
        text = clean_text(" ".join(row.stripped_strings))
        ths = row.find_all("th")

        if len(ths) < 10:
            continue

        for map_name in map_names:
            if map_name in text:
                map_ranges.append((i, map_name))
                break

    final_ranges = []
    for idx, (start_i, map_name) in enumerate(map_ranges):
        end_i = map_ranges[idx + 1][0] if idx + 1 < len(map_ranges) else len(rows)
        final_ranges.append((map_name, start_i, end_i))

    return final_ranges


def parse_comp_from_row(row):
    """
    Row format:
    td[0] = team/match name
    td[1] = toggle
    td[2:] = 28 agent columns
    selected agents have class mod-picked or mod-picked-lite
    """
    cells = row.find_all("td")

    if len(cells) < 2 + len(AGENT_ORDER):
        return None

    agent_cells = cells[2:2 + len(AGENT_ORDER)]
    picked_agents = []

    for agent, cell in zip(AGENT_ORDER, agent_cells):
        classes = cell.get("class", [])
        if "mod-picked" in classes or "mod-picked-lite" in classes:
            picked_agents.append(agent)

    if len(picked_agents) != 5:
        return None

    return tuple(picked_agents)


def main():
    html = load_html(HTML_FILE)
    soup = BeautifulSoup(html, "html.parser")
    rows = soup.find_all("tr")

    map_ranges = get_map_ranges(rows)

    map_comp_counters = {}
    overall_counter = Counter()

    debug_examples = []

    for map_name, start_i, end_i in map_ranges:
        map_comp_counters[map_name] = Counter()

        for row in rows[start_i:end_i]:
            classes = row.get("class", [])

            # only main team rows
            if "pr-matrix-row" not in classes:
                continue

            if "mod-dropdown" in classes:
                continue

            comp = parse_comp_from_row(row)
            if not comp:
                continue

            comp_string = " / ".join(comp)
            map_comp_counters[map_name][comp_string] += 1
            overall_counter[comp_string] += 1

            if len(debug_examples) < 8:
                text = clean_text(" ".join(row.stripped_strings))
                debug_examples.append({
                    "map": map_name,
                    "team": text,
                    "comp": comp_string
                })

    result = {
        "event": "Valorant Masters Santiago 2026",
        "map_comps": {},
        "overall_comps": []
    }

    for map_name, counter in map_comp_counters.items():
        result["map_comps"][map_name] = [
            {"comp": comp, "count": count}
            for comp, count in counter.most_common()
        ]

    result["overall_comps"] = [
        {"comp": comp, "count": count}
        for comp, count in overall_counter.most_common()
    ]

    Path("data/parsed_maps").mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    print(f"Saved comp data to {OUTPUT_FILE}")

    print("\nTop 5 overall comps:")
    for item in result["overall_comps"][:5]:
        print(f"  {item['comp']} -> {item['count']}")

    print("\nTop 3 comps per map:")
    for map_name, comps in result["map_comps"].items():
        print(f"\n{map_name}:")
        if not comps:
            print("  No comps found")
            continue
        for item in comps[:3]:
            print(f"  {item['comp']} -> {item['count']}")

    print("\nDebug examples:")
    for ex in debug_examples:
        print(ex)


if __name__ == "__main__":
    main()