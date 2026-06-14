import json
import random
from collections import defaultdict

from core.schema.graph import load_graph


# =========================
# REAL MONEY SYSTEM v4
# =========================

# Simulated affiliate / revenue potential per topic
AFFILIATE_VALUE = {
    "linux performance tuning": 3.5,
    "docker debugging": 2.8,
    "cpu high usage fix": 4.2,
    "network troubleshooting guide": 2.5,
    "disk io bottlenecks fix": 4.5,
    "systemd service failed fix": 3.0,
    "ubuntu server optimization": 3.2
}


# =========================
# TRAFFIC POTENTIAL MODEL
# =========================

def traffic_potential(node):
    """
    Simulates SEO traffic probability based on topic value.
    """
    score = 0.0

    for t in node.get("topics", []):
        score += AFFILIATE_VALUE.get(t.lower(), 1.0)

    return round(score, 2)


# =========================
# MONEY PAGE DETECTOR (REAL)
# =========================

def detect_high_value_pages(graph, threshold=5.0):
    pages = []

    for node in graph:
        score = traffic_potential(node)

        if score >= threshold:
            pages.append({
                "slug": node["slug"],
                "title": node["title"],
                "value_score": score
            })

    return sorted(pages, key=lambda x: x["value_score"], reverse=True)


# =========================
# CTR OPTIMIZATION ENGINE
# =========================

def optimize_title(title):
    hooks = [
        " (2026 Guide)",
        " - Step-by-Step Fix",
        " - Complete Solution",
        " - Fast Fix Method",
        " - Pro Level Guide"
    ]

    if random.random() < 0.6:
        return title + random.choice(hooks)

    return title


# =========================
# AFFILIATE INJECTION ENGINE
# =========================

def inject_affiliate_links(content, topics):
    """
    Simulates monetization insertion points.
    """

    if not topics:
        return content

    links = []

    for t in topics:
        if "docker" in t:
            links.append("[Recommended Docker Hosting Tool](#affiliate)")
        elif "linux" in t:
            links.append("[Linux Monitoring Tool](#affiliate)")
        elif "cpu" in t:
            links.append("[Server Performance Tool](#affiliate)")
        else:
            links.append("[DevOps Tool](#affiliate)")

    if links:
        content += "\n\n## 💰 Recommended Tools\n"
        content += "\n".join(links)

    return content


# =========================
# INTERNAL LINK BOOSTING
# =========================

def boost_money_pages(graph, pages):
    """
    Simulates pushing internal links toward high-value pages.
    """

    money_slugs = {p["slug"] for p in pages}

    boosts = defaultdict(list)

    for node in graph:
        for t in node.get("topics", []):
            for p in pages:
                if t.lower() in p["title"].lower():
                    boosts[p["slug"]].append(node["slug"])

    return {
        "money_pages": list(money_slugs),
        "boost_map": dict(boosts)
    }


# =========================
# CONTENT REFRESH SIGNAL
# =========================

def refresh_candidates(graph):
    """
    Finds pages that should be updated for SEO gains.
    """

    candidates = []

    for node in graph:
        score = traffic_potential(node)

        if score > 3.0 and score < 5.0:
            candidates.append({
                "slug": node["slug"],
                "title": node["title"],
                "action": "refresh_content"
            })

    return candidates


# =========================
# MAIN ENGINE
# =========================

def run_monetization_v4():

    graph = load_graph()

    print("\n🔥 MONETIZATION v4 REAL MONEY SYSTEM\n")

    # 1. High value pages
    high_value = detect_high_value_pages(graph)

    print("[HIGH VALUE PAGES]")
    print(json.dumps(high_value, indent=2))

    # 2. Content refresh candidates
    refresh = refresh_candidates(graph)

    print("\n[CONTENT REFRESH CANDIDATES]")
    print(json.dumps(refresh, indent=2))

    # 3. Internal link boost system
    boost = boost_money_pages(graph, high_value)

    print("\n[INTERNAL LINK BOOST MAP]")
    print(json.dumps(boost, indent=2))

    print("\n✅ MONETIZATION v4 COMPLETE\n")


# =========================
# ENTRYPOINT
# =========================

if __name__ == "__main__":
    run_monetization_v4()
