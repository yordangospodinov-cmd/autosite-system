import os
import re
import random
from collections import defaultdict

POSTS_DIR = os.path.expanduser(
    "~/autosite-system/sites/site1-linux-hugo/content/posts"
)

# -----------------------------
# SEO TOPIC CLUSTERS
# -----------------------------
CLUSTERS = {
    "linux": [
        "high cpu usage",
        "slow performance",
        "network not working",
        "service not starting",
        "boot failure",
        "disk usage"
    ],
    "network": [
        "ssh connection refused",
        "network not working",
        "dns issues"
    ],
    "systemd": [
        "service not starting",
        "systemctl"
    ],
    "docker": [
        "docker permission denied",
        "docker container"
    ]
}


# -----------------------------
# HELPERS
# -----------------------------

def extract_title_and_slug(content: str):
    title_match = re.search(r'^title:\s*"?(.+?)"?\s*$', content, re.MULTILINE)
    slug_match = re.search(r'^slug:\s*"?(.+?)"?\s*$', content, re.MULTILINE)

    title = title_match.group(1).strip().lower() if title_match else ""
    slug = slug_match.group(1).strip() if slug_match else ""

    return title, slug


def detect_cluster(title: str):
    title = title.lower()

    for cluster, keywords in CLUSTERS.items():
        if cluster in title:
            return cluster

        for k in keywords:
            if k in title:
                return cluster

    return "linux"


def load_posts():
    posts = []

    for f in os.listdir(POSTS_DIR):
        if not f.endswith(".md"):
            continue

        path = os.path.join(POSTS_DIR, f)

        with open(path, "r", encoding="utf-8") as file:
            content = file.read()

        title, slug = extract_title_and_slug(content)

        posts.append({
            "file": path,
            "content": content,
            "title": title,
            "slug": slug
        })

    return posts


# -----------------------------
# GRAPH BUILDER
# -----------------------------

def build_graph(posts):
    graph = defaultdict(list)

    for p in posts:
        cluster = detect_cluster(p["title"])

        for other in posts:
            if p["file"] == other["file"]:
                continue

            other_cluster = detect_cluster(other["title"])

            # same cluster = strong relation
            if cluster == other_cluster:
                graph[p["file"]].append(other)

    return graph


# -----------------------------
# INJECTION ENGINE
# -----------------------------

def clean_existing_block(content: str):
    # remove old related block if exists
    return re.sub(
        r"\n## Related Articles.*",
        "",
        content,
        flags=re.DOTALL
    )


def inject_related(posts, graph):
    for p in posts:
        file = p["file"]

        related = graph.get(file, [])

        if not related:
            continue

        random.shuffle(related)
        related = related[:3]

        block = "\n## Related Articles\n"

        for r in related:
            title = r["title"].title()

            # prefer real slug if exists
            slug = r["slug"] if r["slug"] else title.lower().replace(" ", "-")

            block += f"- [{title}](/{slug}/)\n"

        content = clean_existing_block(p["content"])
        updated = content.strip() + "\n" + block

        with open(file, "w", encoding="utf-8") as f:
            f.write(updated)


# -----------------------------
# MAIN ENTRY
# -----------------------------

def run_linking():
    posts = load_posts()
    graph = build_graph(posts)
    inject_related(posts, graph)


if __name__ == "__main__":
    run_linking()
