import random
import os
from article_generator import generate_article, save_article

SITES = [
    "site1-linux",
    "site2-docker",
    "site3-pi"
]

def generate_batch(count=5):
    results = []

    for _ in range(count):
        site = random.choice(SITES)

        # override site path dynamically
        from article_generator import SITE_PATH
        import article_generator
        article_generator.SITE_PATH = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
            "sites",
            site
        )

        title, content = generate_article()
        path = save_article(title, content)

        print(f"[{site}] -> {path}")
        results.append(path)

    return results


if __name__ == "__main__":
    generate_batch(10)
