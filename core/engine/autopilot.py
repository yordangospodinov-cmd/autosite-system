import time
from datetime import datetime

from core.generator.article_generator import generate_article
from core.seo.internal_links import inject_keyword_links
from core.semantic.similarity import find_similar_articles
from core.semantic.embedder import embed_text
from core.semantic.topic_selector import select_next_topic
from core.schema.graph import save_to_graph, load_graph
from core.publisher.hugo import publish_article


# =========================
# CONFIG
# =========================

TOP_K = 5
THRESHOLD = 0.72
DELAY_SECONDS = 2


# =========================
# RELATED BLOCK
# =========================

def build_related_block(related):
    if not related:
        return ""

    block = "\n\n## 🔗 Related Articles\n"

    for item in related:
        block += f"- [{item['title']}](/posts/{item['slug']}/)\n"

    return block


# =========================
# MAIN PIPELINE
# =========================

def process_article(site, fallback_topics=None):

    if fallback_topics is None:
        fallback_topics = [
            "linux performance tuning",
            "docker container debugging",
            "systemd service failures",
            "network troubleshooting",
            "cpu high usage issues",
            "disk io bottlenecks",
            "ubuntu server optimization"
        ]

    # 1. SMART TOPIC SELECTION (NEW)
    topic = select_next_topic(fallback_topics)

    # 2. GENERATE ARTICLE
    article = generate_article(site=site, topic=topic)

    # 3. SEO KEYWORD LAYER
    article["content"] = inject_keyword_links(article["content"])

    # 4. SEMANTIC EMBEDDING
    embedding = embed_text(article["content"])

    # 5. LOAD GRAPH MEMORY
    graph = load_graph()

    # 6. FIND SIMILAR ARTICLES
    related = find_similar_articles(
        embedding,
        graph,
        top_k=TOP_K,
        threshold=THRESHOLD
    )

    # 7. INJECT RELATED ARTICLES
    article["content"] += build_related_block(related)

    # 8. PUBLISH TO HUGO
    publish_article(site, article)

    # 9. SAVE TO GRAPH (MEMORY)
    save_to_graph({
        "slug": article["slug"],
        "title": article["title"],
        "embedding": embedding,
        "site": site,
        "topics": article.get("topics", []),
        "created_at": datetime.utcnow().isoformat()
    })

    return article


# =========================
# AUTOPILOT LOOP
# =========================

def run_autopilot(sites, delay=2):

    print("[SYSTEM] AUTOSITE FINAL SEMANTIC ENGINE V3 STARTED")

    while True:
        for site in sites:
            try:
                print(f"[AUTOPILOT] Running site: {site}")

                process_article(site)

                time.sleep(delay)

            except Exception as e:
                print(f"[ERROR] {e}")
                time.sleep(5)


# =========================
# ENTRYPOINT
# =========================

if __name__ == "__main__":

    sites = [
        "site1-linux",
        "site2-docker",
        "site3-pi"
    ]

    run_autopilot(sites)
