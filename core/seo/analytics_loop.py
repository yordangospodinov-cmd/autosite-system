import random


def fetch_fake_search_console_data(slug):
    """
    Replace later with real Google Search Console API
    """

    return {
        "impressions": random.randint(50, 5000),
        "clicks": random.randint(0, 300),
        "ctr": round(random.uniform(0.01, 0.12), 3),
        "avg_position": random.randint(1, 50)
    }


def score_content_performance(data):
    """
    Real SEO performance score
    """

    return (
        data["clicks"] * 2 +
        data["ctr"] * 100 +
        (50 - data["avg_position"])
    )
