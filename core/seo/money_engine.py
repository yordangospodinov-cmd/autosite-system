from core.schema.graph import load_graph
from core.seo.analytics_loop import fetch_fake_search_console_data, score_content_performance
from core.seo.indexing import ping_google_sitemap
from core.seo.affiliate import inject_affiliate_links


def run_money_engine():

    graph = load_graph()

    print("\n🔥 REAL WORLD MONETIZATION ENGINE STARTED\n")

    # 1. SEO ANALYTICS LOOP
    scored = []

    for node in graph:
        data = fetch_fake_search_console_data(node["slug"])
        score = score_content_performance(data)

        scored.append({
            "slug": node["slug"],
            "title": node["title"],
            "seo_score": score
        })

    scored = sorted(scored, key=lambda x: x["seo_score"], reverse=True)

    print("[TOP PERFORMING CONTENT]")
    for s in scored[:5]:
        print(s)

    # 2. INDEXING SIGNAL
    urls = [f"http://localhost:1313/{n['slug']}/" for n in graph]
    ping_google_sitemap("sitemap.xml")

    # 3. AFFILIATE INJECTION PREP
    print("\n[AFFILIATE SYSTEM READY]")
    print("System ready to inject monetization links during publishing")

    print("\n🔥 MONETIZATION ENGINE COMPLETE\n")


if __name__ == "__main__":
    run_money_engine()
