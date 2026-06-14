import time
import random
from core.generator.article_generator import generate_article

SITES = [
    "site1-linux",
    "site2-docker",
    "site3-pi",
]


def run_batch(batch_size=5, delay=3):
    for i in range(batch_size):
        site = random.choice(SITES)

        print(f"[BATCH] Generating for {site} ({i+1}/{batch_size})")

        generate_article(site)

        time.sleep(delay)


if __name__ == "__main__":
    run_batch(batch_size=10, delay=2)
