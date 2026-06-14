import os
import time
import json
import xml.etree.ElementTree as ET
from datetime import datetime


# =========================
# CONFIG
# =========================

BASE_URL = "http://localhost:1313"
SITE_DIR = "sites"

SITEMAP_PATH_TEMPLATE = "{site}/public/sitemap.xml"
PUBLIC_DIR_TEMPLATE = "{site}/public"


# =========================
# SITEMAP INDEX BUILDER
# =========================

def rebuild_sitemap(site):
    """
    Regenerates a simple sitemap from generated markdown files.
    """

    content_dir = f"{SITE_DIR}/{site}/content/posts"

    if not os.path.exists(content_dir):
        return

    urls = []

    for file in os.listdir(content_dir):
        if file.endswith(".md"):
            slug = file.replace(".md", "")
            urls.append(f"{BASE_URL}/{slug}/")

    sitemap = ET.Element("urlset")
    sitemap.set("xmlns", "http://www.sitemaps.org/schemas/sitemap/0.9")

    for url in urls:
        url_tag = ET.SubElement(sitemap, "url")
        loc = ET.SubElement(url_tag, "loc")
        loc.text = url

        lastmod = ET.SubElement(url_tag, "lastmod")
        lastmod.text = datetime.utcnow().isoformat()

    tree = ET.ElementTree(sitemap)

    public_dir = PUBLIC_DIR_TEMPLATE.format(site=site)
    os.makedirs(public_dir, exist_ok=True)

    output_path = os.path.join(public_dir, "sitemap.xml")
    tree.write(output_path, encoding="utf-8", xml_declaration=True)

    print(f"[SEO] Sitemap rebuilt for {site}")


# =========================
# PING SYSTEM (INDEXING SIMULATION)
# =========================

def ping_search_engines(site):
    """
    Simulates search engine indexing trigger.
    (In real system you'd call Google/Bing ping endpoints or IndexNow)
    """

    sitemap_url = f"{BASE_URL}/sites/{site}/public/sitemap.xml"

    print(f"[SEO] Ping sent for sitemap: {sitemap_url}")


# =========================
# SEO HEALTH CHECK
# =========================

def seo_health_check(site):
    """
    Basic diagnostics for content growth.
    """

    content_dir = f"{SITE_DIR}/{site}/content/posts"

    if not os.path.exists(content_dir):
        return {"status": "missing"}

    files = os.listdir(content_dir)

    return {
        "site": site,
        "articles": len(files),
        "status": "ok"
    }


# =========================
# MAIN MONETIZATION PIPELINE
# =========================

def run_monetization_layer(sites):
    """
    Runs SEO monetization operations.
    """

    print("[MONETIZATION] Layer v1 started")

    while True:
        for site in sites:

            try:
                rebuild_sitemap(site)
                ping_search_engines(site)

                health = seo_health_check(site)
                print(f"[SEO HEALTH] {json.dumps(health)}")

                time.sleep(5)

            except Exception as e:
                print(f"[MONETIZATION ERROR] {e}")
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

    run_monetization_layer(sites)
