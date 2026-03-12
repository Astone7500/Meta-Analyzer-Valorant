from pathlib import Path

file_path = Path("data/map_pages/masters_santiago_2026_agents.html")
html = file_path.read_text(encoding="utf-8")

print("File loaded")
print("Length:", len(html))
print("Has html tag:", "<html" in html.lower())
print("Has Breeze:", "Breeze" in html)
print("Has Bind:", "Bind" in html)
print("Has Pick Rate:", "Pick Rate" in html)
print("Has Attack:", "Attack" in html)
print("Has Defense:", "Defense" in html)