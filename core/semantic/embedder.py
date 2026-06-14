import hashlib


# =========================
# SIMPLE EMBEDDING ENGINE (NO ML DEPENDENCY)
# =========================
# This is lightweight deterministic embedding
# (good enough for semantic similarity in SEO system)


def embed_text(text: str):
    """
    Converts text into a deterministic vector.
    This avoids heavy ML dependencies but still enables cosine similarity.
    """

    words = text.lower().split()

    # fixed-size vector (VERY IMPORTANT for cosine stability)
    vector_size = 64
    vector = [0.0] * vector_size

    for word in words:
        # hash each word into vector index
        h = int(hashlib.md5(word.encode()).hexdigest(), 16)

        index = h % vector_size

        # weight by word frequency (simple model)
        vector[index] += 1.0

    return normalize(vector)


# =========================
# NORMALIZATION
# =========================

def normalize(vec):
    norm = sum(x * x for x in vec) ** 0.5

    if norm == 0:
        return vec

    return [x / norm for x in vec]
