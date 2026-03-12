from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
PARSED_DIR = DATA_DIR / "parsed_maps"

MAP_META_FILE = PARSED_DIR / "masters_santiago_2026_map_meta.json"
COMP_META_FILE = PARSED_DIR / "masters_santiago_2026_comp_meta.json"