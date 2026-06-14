import json
import random
from collections import defaultdict

from core.schema.graph import load_graph


# =========================
# CONFIG
# =========================

KEYWORD_VALUE = {
    "linux performance tuning": 0.9,
    "cpu high usage issues": 0.8,
    "disk io bottlenecks": 0.85,
    "network troubleshooting": 0.75,
    "docker container debugging": 0.7,
    "systemd service failures": 0.65,
    "ubuntu server optimization": 0.8
}


# =========================
# CONTENT SCORE
# =========================

def score_article(node):
    topics = node.get("topics", [])
    if not topics:
        return 0.0

    score = sum(KEYWORD_VALUE.get(t, 0.3) for t in topics)
    return round(score / len(topics), 3)


# =========================
# TOPIC AUTHORITY
# =========================

def compute_topic_authority(graph):
    freq = defaultdict(int)

    for node in graph:
        for t in node.get("topics", []):
            freq[t] += 1

    return dict(freq)


# =========================
# MONEY PAGES (FIXED - NO DUPLICATES)
# =========================

def detect_money_pages(graph, limit=10):
    seen = set()
    results = []

    for node in graph:
        slug = node.get("slug")

        if slug in seen:
            continue

        seen.add(slug)

        score = score_article(node)

        if score >= 0.8:
            results.append({
                "slug": slug,
                "title": node.get("title"),
                "score": score
            })

    return sorted(results, key=lambda x: x["score"], reverse=True)[:limit]


# =========================
# INTERNAL CLUSTERS
# =========================

def build_clusters(graph):
    clusters = defaultdict(list)

    for node in graph:
        for t in node.get("topics", []):
            clusters[t].append(node["slug"])

    return clusters


# =========================
# MAIN REPORT
# =========================

def run_monetization_v2():

    graph = load_graph()

    print("\n[MONETIZATION v2 FIXED] ANALYSIS STARTED\n")

    authority = compute_topic_authority(graph)
    print("[TOPIC AUTHORITY]")
    print(json.dumps(authority, indent=2))

    money_pages = detect_money_pages(graph)

    print("\n[MONEY PAGES - DEDUPED]")
    print(json.dumps(money_pages, indent=2))

    clusters = build_clusters(graph)

    print("\n[INTERNAL LINK CLUSTERS]")
    print(json.dumps(clusters, indent=2))

    print("\n[MONETIZATION v2 FIXED COMPLETE]\n")


if __name__ == "__main__":
    run_monetization_v2()
