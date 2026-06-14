from collections import defaultdict
import random

from core.schema.graph import load_graph


# =========================
# 1. NICHE EXPANSION ENGINE
# =========================

EXPANSION_MAP = {
    "linux": ["kernel tuning", "process management", "memory optimization"],
    "docker": ["container orchestration", "docker security", "compose scaling"],
    "network": ["latency optimization", "dns troubleshooting", "routing issues"],
    "cpu": ["cpu scheduling", "load balancing", "thread optimization"],
    "disk": ["ssd optimization", "io scheduling", "filesystem tuning"]
}


def expand_niches():
    """
    Generates new content opportunities (programmatic SEO expansion)
    """

    ideas = []

    for base, expansions in EXPANSION_MAP.items():
        for e in expansions:
            ideas.append(f"{base} {e}")

    return ideas


# =========================
# 2. CONTENT PRIORITY ENGINE
# =========================

def compute_priority(graph):
    """
    Determines what to scale next based on content density
    """

    freq = defaultdict(int)

    for node in graph:
        for t in node.get("topics", []):
            freq[t] += 1

    sorted_topics = sorted(freq.items(), key=lambda x: x[1], reverse=True)

    return sorted_topics


# =========================
# 3. MONEY FUNNEL DETECTION
# =========================

def detect_funnel_pages(graph):
    """
    Finds pages that can become "money entry points"
    """

    funnels = []

    for node in graph:
        topics = node.get("topics", [])

        score = 0
        for t in topics:
            if "optimization" in t or "fix" in t:
                score += 2
            if "performance" in t:
                score += 3

        if score >= 3:
            funnels.append({
                "slug": node["slug"],
                "title": node["title"],
                "funnel_score": score
            })

    return sorted(funnels, key=lambda x: x["funnel_score"], reverse=True)


# =========================
# 4. SCALING STRATEGY ENGINE
# =========================

def scaling_recommendations(graph):

    priority = compute_priority(graph)
    funnels = detect_funnel_pages(graph)
    ideas = expand_niches()

    return {
        "top_clusters": priority[:5],
        "money_funnels": funnels[:5],
        "new_content_opportunities": random.sample(ideas, 5)
    }


# =========================
# ENTRYPOINT
# =========================

def run_scaling_engine():

    graph = load_graph()

    print("\n🚀 BUSINESS SCALING ENGINE V6\n")

    report = scaling_recommendations(graph)

    print("[TOP CLUSTERS]")
    print(report["top_clusters"])

    print("\n[MONEY FUNNELS]")
    print(report["money_funnels"])

    print("\n[NEW CONTENT OPPORTUNITIES]")
    print(report["new_content_opportunities"])

    print("\n🚀 SCALING ENGINE COMPLETE\n")


if __name__ == "__main__":
    run_scaling_engine()
