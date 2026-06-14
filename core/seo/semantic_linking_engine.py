import os
import re
import math
from collections import defaultdict

POSTS_DIR = os.path.expanduser(
    "~/autosite-system/sites/site1-linux-hugo/content/posts"
)

# -----------------------------
# SIMPLE SEMANTIC MODEL
# -----------------------------

def tokenize(text):
    return re.findall(r"[a-zA-Z]+", text.lower())


def vectorize(text):
    tokens = tokenize(text)
    freq = defaultdict(int)

    for t in tokens:
        freq[t] += 1

    return freq


def cosine_sim(a, b):
    all_keys = set(a.keys()) | set(b.keys())

    dot = sum(a[k] * b[k] for k in all_keys)
    mag_a = math.sqrt(sum(v * v for v in a.values()))
    mag_b = math.sqrt(sum(v * v for v in b.values()))

    if mag_a == 0 or mag_b == 0:
        return 0

    return dot / (mag_a * mag_b)


# -----------------------------
# LOAD POSTS
# -----------------------------

def load_posts():
    posts = []

    for f in os.listdir(POSTS_DIR):
        if not f.endswith(".md"):
            continue

        path = os.path.join(POSTS_DIR, f)

        with open(path, "r", encoding="utf-8") as file:
            content = file.read()

        title_match = re.search(r"title:\s*\"(.+?)\"", content)
        title = title_match.group(1) if title_match else ""

        posts.append({
            "file": path,
            "title": title,
            "content": content,
            "vector": vectorize(title)
        })

    return posts


# -----------------------------
# BUILD SEMANTIC GRAPH
# -----------------------------

def build_graph(posts):
    graph = defaultdict(list)

    for i, p1 in enumerate(posts):
        for j, p2 in enumerate(posts):
            if i == j:
                continue

            score = cosine_sim(p1["vector"], p2["vector"])

            if score > 0.10:  # semantic threshold
                graph[p1["file"]].append((score, p2))

    return graph


# -----------------------------
# INJECT LINKS
# -----------------------------

def clean_block(content):
    return re.sub(r"\n## Related Articles.*", "", content, flags=re.DOTALL)


def inject(posts, graph):
    for p in posts:
        file = p["file"]

        if file not in graph:
            continue

        related = sorted(graph[file], key=lambda x: x[0], reverse=True)[:3]

        block = "\n## Related Articles\n"

        for score, r in related:
            title = r["title"].strip()
            slug = title.lower().replace(" ", "-")

            block += f"- [{title}](/{slug}/)\n"

        updated = clean_block(p["content"]).strip() + "\n" + block

        with open(file, "w", encoding="utf-8") as f:
            f.write(updated)


def run():
    posts = load_posts()
    graph = build_graph(posts)
    inject(posts, graph)


if __name__ == "__main__":
    run()
