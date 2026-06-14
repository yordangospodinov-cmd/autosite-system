import json
import os

DB_PATH = os.path.expanduser("~/autosite-system/data/performance.json")


def load_db():
    if not os.path.exists(DB_PATH):
        return {}

    with open(DB_PATH, "r") as f:
        return json.load(f)


def save_db(db):
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    with open(DB_PATH, "w") as f:
        json.dump(db, f, indent=2)


def update_score(slug, clicks=0, impressions=0):
    db = load_db()

    if slug not in db:
        db[slug] = {"clicks": 0, "impressions": 0, "score": 0}

    db[slug]["clicks"] += clicks
    db[slug]["impressions"] += impressions

    # CTR-based scoring
    if db[slug]["impressions"] > 0:
        db[slug]["score"] = db[slug]["clicks"] / db[slug]["impressions"]

    save_db(db)


def get_score(slug):
    db = load_db()
    return db.get(slug, {}).get("score", 0)
