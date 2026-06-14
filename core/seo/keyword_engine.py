import random

# Simulated keyword database (can later be replaced with Ahrefs / GSC / API)
KEYWORDS = {
    "linux slow performance": {"volume": 22000, "difficulty": 55},
    "fix high cpu linux": {"volume": 18000, "difficulty": 40},
    "docker permission denied": {"volume": 15000, "difficulty": 35},
    "linux network not working": {"volume": 26000, "difficulty": 70},
    "systemd service not starting": {"volume": 14000, "difficulty": 45},
}


def get_keywords():
    return KEYWORDS


def pick_best_keyword():
    scored = []

    for k, v in KEYWORDS.items():
        score = v["volume"] - (v["difficulty"] * 100)
        scored.append((k, score))

    scored.sort(key=lambda x: x[1], reverse=True)

    return random.choice(scored[:3])[0]


def keyword_to_problem(keyword: str):
    return keyword.replace("fix", "").replace("linux", "").strip()
