import json
from app.config import MAP_META_FILE, COMP_META_FILE


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_map_meta():
    return load_json(MAP_META_FILE)


def load_comp_meta():
    return load_json(COMP_META_FILE)