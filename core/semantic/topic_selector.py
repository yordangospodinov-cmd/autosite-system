from core.schema.graph import load_graph


# =========================
# TOPIC INTELLIGENCE ENGINE
# =========================

def select_next_topic(fallback_topics):
    """
    Chooses next topic based on graph frequency.
    More used topics = stronger SEO cluster = higher probability.
    """

    graph = load_graph()

    if not graph:
        return fallback_topics[0]

    freq = {}

    for node in graph:
        for t in node.get("topics", []):
            freq[t] = freq.get(t, 0) + 1

    if not freq:
        return fallback_topics[0]

    # sort by popularity (SEO gravity effect)
    sorted_topics = sorted(freq.items(), key=lambda x: x[1], reverse=True)

    # 70% bias toward existing clusters, 30% exploration
    import random

    if random.random() < 0.7:
        return sorted_topics[0][0]

    return random.choice(fallback_topics)
