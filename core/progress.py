"""Saves unlocked levels and statistics to data/progress.json."""
import json
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "data" / "progress.json"
DEFAULT = {"unlocked": 1, "wins": {"Easy": 0, "Medium": 0, "Hard": 0},
           "losses": 0, "rooms": 0}


def load():
    try:
        return {**DEFAULT, **json.loads(FILE.read_text())}
    except (OSError, ValueError):
        return json.loads(json.dumps(DEFAULT))


def save(progress):
    FILE.write_text(json.dumps(progress, indent=2))
