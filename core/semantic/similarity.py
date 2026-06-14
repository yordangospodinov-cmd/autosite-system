import math


# =========================
# COSINE SIMILARITY
# =========================

def cosine_similarity(a, b):
    if not a or not b:
        return 0.0

    dot = 0.0
    norm_a = 0.0
    norm_b = 0.0

    for x, y in zip(a, b):
        dot += x * y
        norm_a += x * x
        norm_b += y * y

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot / (math.sqrt(norm_a) * math.sqrt(norm_b))


# =========================
# MAIN FUNCTION (FIXED API)
# =========================

def find_similar_articles(query_embedding, graph, top_k=5, threshold=0.72):
    results = []

    for node in graph:
        emb = node.get("embedding")

        if not emb:
            continue

        score = cosine_similarity(query_embedding, emb)

        if score >= threshold:
            results.append({
                "slug": node.get("slug"),
                "title": node.get("title"),
                "score": score
            })

    results.sort(key=lambda x: x["score"], reverse=True)

    return results[:top_k]
