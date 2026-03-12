from pathlib import Path
import re
import json

HTML_FILE = "data/map_pages/masters_santiago_2026_agents.html"

AGENT_ORDER = [
    "viper", "yoru", "omen", "sova", "neon", "astra", "waylay", "fade",
    "killjoy", "skye", "raze", "cypher", "harbor", "chamber", "tejo",
    "brimstone", "phoenix", "jett", "vyse", "iso", "kayo", "veto",
    "gekko", "breach", "clove", "deadlock", "reyna", "sage"
]


def load_html(path):
    return Path(path).read_text(encoding="utf-8")


def clean_text(text):
    text = re.sub(r"<.*?>", " ", text, flags=re.DOTALL)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_rows(html):
    return re.findall(r'<tr class="pr-global-row.*?</tr>', html, flags=re.DOTALL)


def extract_td_values(row_html):
    td_values = re.findall(r"<td[^>]*>(.*?)</td>", row_html, flags=re.DOTALL)
    cleaned = [clean_text(x) for x in td_values]
    return cleaned


def parse_row(values):
    map_name = values[0].strip()
    map_name = re.sub(r"^[A-Z]\s+", "", map_name)
    if not map_name:
        map_name = "ALL"

    maps_played = int(values[1])
    atk_win = int(values[2].replace("%", ""))
    def_win = int(values[3].replace("%", ""))

    raw_agent_rates = values[4:4 + len(AGENT_ORDER)]
    agent_rates = {}

    for agent, value in zip(AGENT_ORDER, raw_agent_rates):
        agent_rates[agent] = int(value.replace("%", ""))

    return {
        "map": map_name,
        "maps_played": maps_played,
        "atk_win_pct": atk_win,
        "def_win_pct": def_win,
        "agent_pick_rates": agent_rates
    }


def main():
    html = load_html(HTML_FILE)
    rows = extract_rows(html)

    parsed = []
    for row in rows:
        values = extract_td_values(row)
        if len(values) >= 4 + len(AGENT_ORDER):
            parsed.append(parse_row(values))

    for row in parsed:
        print(f"\n=== {row['map']} ===")
        print("Maps played:", row["maps_played"])
        print("ATK WIN:", f"{row['atk_win_pct']}%")
        print("DEF WIN:", f"{row['def_win_pct']}%")

        top_agents = sorted(
            row["agent_pick_rates"].items(),
            key=lambda x: x[1],
            reverse=True
        )[:5]

        print("Top 5 picked agents:")
        for agent, pct in top_agents:
            print(f"  {agent}: {pct}%")

    Path("data/parsed_maps").mkdir(parents=True, exist_ok=True)
    output_file = "data/parsed_maps/masters_santiago_2026_map_meta.json"

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(parsed, f, indent=2)

    print(f"\nSaved parsed map data to {output_file}")


if __name__ == "__main__":
    main()