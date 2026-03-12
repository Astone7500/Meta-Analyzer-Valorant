import requests
from pathlib import Path
from map_urls import MAP_URLS

OUTPUT_DIR = Path("data/raw_pages")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def fetch_page(url):
    response = requests.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()
    return response.text

def main():
    for map_name, url in MAP_URLS.items():
        print(f"Fetching {map_name}...")
        html = fetch_page(url)

        output_file = OUTPUT_DIR / f"{map_name}.html"
        output_file.write_text(html, encoding="utf-8")
        print(f"Saved -> {output_file}")

if __name__ == "__main__":
    main()