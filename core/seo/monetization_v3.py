import json
import random
from collections import defaultdict

from core.schema.graph import load_graph


# =========================
# REAL SEO MONEY ENGINE
# =========================

# Simulated keyword demand + value (proxy for real SEO tools like Ahrefs)
KEYWORD_DB = {
    "linux performance tuning": {"volume": 12000, "cpc": 1.8, "competition": 0.6},
    "docker debugging": {"volume": 18000, "cpc": 2.1, "competition": 0.7},
    "cpu high usage fix": {"volume": 9000, "cpc": 2.5, "competition": 0.5},
    "network troubleshooting guide": {"volume": 14000, "cpc": 1.9, "competition": 0.4},
    "disk io bottlenecks fix": {"volume": 7000, "cpc": 2.8, "competition": 0.3},
    "systemd service failed fix": {"volume": 6000, "cpc": 2.2, "competition": 0.4},
}


# =========================
# SCORE FUNCTION (REAL SEO LOGIC)
# =========================

def keyword_score(data):
    """
    SEO value formula:
    (volume * CPC) / competition
    """
    return (data["volume"] * data["cpc"]) / max(data["competition"], 0.1)


# =========================
# FIND MONEY KEYWORDS
# =========================

def find_money_keywords():
    scored = []

    for k, v in KEYWORD_DB.items():
        scored.append({
            "keyword": k,
            "score": round(keyword_score(v), 2),
            "volume": v["volume"],
            "cpc": v["cpc"],
            "competition": v["competition"]
        })

    return sorted(scored, key=lambda x: x["score"], reverse=True)


# =========================
# CONTENT GAP ANALYSIS
# =========================

def detect_content_gaps(graph):
    """
    Finds missing topics compared to keyword DB.
    """
    existing = set()

    for node in graph:
        for t in node.get("topics", []):
            existing.add(t.lower())

    gaps = []

    for k in KEYWORD_DB.keys():
        if k.lower() not in existing:
            gaps.append(k)

    return gaps


# =========================
# MONEY PAGES PRIORITY ENGINE
# =========================

def prioritize_pages(graph):
    pages = []

    for node in graph:
        score = 0

        for t in node.get("topics", []):
            data = KEYWORD_DB.get(t.lower())

            if data:
                score += keyword_score(data)

        pages.append({
            "slug": node["slug"],
            "title": node["title"],
            "score": round(score, 2)
        })

    return sorted(pages, key=lambda x: x["score"], reverse=True)


# =========================
# MAIN REPORT
# =========================

def run_monetization_v3():

    graph = load_graph()

    print("\n[MONETIZATION v3 REAL SEO ENGINE]\n")

    money_keywords = find_money_keywords()
    print("[MONEY KEYWORDS]")
    print(json.dumps(money_keywords, indent=2))

    gaps = detect_content_gaps(graph)
    print("\n[CONTENT GAPS]")
    print(json.dumps(gaps, indent=2))

    pages = prioritize_pages(graph)
    print("\n[PAGE PRIORITY]")
    print(json.dumps(pages[:10], indent=2))

    print("\n[ENGINE COMPLETE]\n")


if __name__ == "__main__":
    run_monetization_v3()
