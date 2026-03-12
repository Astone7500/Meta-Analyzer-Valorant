from pathlib import Path
from bs4 import BeautifulSoup
import re

HTML_FILE = "data/map_pages/masters_santiago_2026_agents.html"


def clean(text):
    return re.sub(r"\s+", " ", text).strip()


def main():
    html = Path(HTML_FILE).read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")

    rows = soup.find_all("tr")

    print(f"Found {len(rows)} <tr> rows total\n")

    for i, row in enumerate(rows):
        text = clean(" ".join(row.stripped_strings))
        imgs = row.find_all("img")
        agent_imgs = [
            img.get("src", "")
            for img in imgs
            if "/img/vlr/game/agents/" in img.get("src", "")
        ]
        tds = row.find_all("td")
        ths = row.find_all("th")

        if "G2 Esports" in text or "Paper Rex" in text or "NRG" in text:
            print("=" * 80)
            print(f"ROW INDEX: {i}")
            print(f"TEXT: {text[:300]}")
            print(f"TD COUNT: {len(tds)}")
            print(f"TH COUNT: {len(ths)}")
            print(f"AGENT IMG COUNT: {len(agent_imgs)}")
            print("AGENT IMGS:")
            for src in agent_imgs[:20]:
                print(" ", src)

            print("\nRAW HTML PREVIEW:")
            print(str(row)[:2500])
            print()

if __name__ == "__main__":
    main()