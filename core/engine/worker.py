import time
import random
from core.generator.article_generator import generate_article
from core.publisher.hugo_publisher import HugoPublisher

publisher = HugoPublisher()

SITES = [
    "site1-linux",
    "site2-docker",
    "site3-pi"
]

def pick_site():
    return random.choice(SITES)

def run_once():
    article = generate_article()
    article.site = pick_site()

    path = publisher.publish(article)
    print("[PUBLISHED]", path)

def run_forever(interval=60):
    while True:
        run_once()
        time.sleep(interval)


if __name__ == "__main__":
    run_forever(30)
