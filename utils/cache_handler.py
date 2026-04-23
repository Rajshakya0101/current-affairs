import json
import os
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
CACHE_FILE = BASE_DIR / "data" / "daily_quiz.json"

def get_today_date():
    return datetime.now().strftime("%Y-%m-%d")

def load_cache():
    if not CACHE_FILE.exists():
        return None
    with CACHE_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)

def save_cache(data):
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with CACHE_FILE.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def get_cached_quiz():
    cache = load_cache()
    if not cache:
        return None
    questions = cache.get("questions", [])
    if cache.get("date") == get_today_date() and isinstance(questions, list) and len(questions) > 0:
        return cache
    return None