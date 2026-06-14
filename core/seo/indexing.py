import requests
from urllib.parse import urljoin


def ping_google_sitemap(sitemap_url):
    """
    Real sitemap ping (Google/Bing style indexing signal)
    """

    endpoints = [
        "https://www.google.com/ping?sitemap=",
        "https://www.bing.com/ping?sitemap="
    ]

    for base in endpoints:
        try:
            url = base + sitemap_url
            requests.get(url, timeout=10)
            print(f"[INDEXING] Pinged: {url}")
        except Exception as e:
            print(f"[INDEXING ERROR] {e}")


def submit_indexnow(urls, key="demo-key"):
    """
    IndexNow protocol (modern indexing system)
    """

    endpoint = "https://api.indexnow.org/indexnow"

    payload = {
        "host": "localhost",
        "key": key,
        "urlList": urls
    }

    try:
        requests.post(endpoint, json=payload, timeout=10)
        print("[INDEXNOW] Submitted URLs")
    except Exception as e:
        print(f"[INDEXNOW ERROR] {e}")
