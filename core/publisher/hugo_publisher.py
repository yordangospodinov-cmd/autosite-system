import os
from core.schema.article_schema import Article

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITES_DIR = os.path.join(BASE_DIR, "sites")

class HugoPublisher:

    def publish(self, article: Article):
        site_path = os.path.join(SITES_DIR, f"{article.site}-hugo", "content", "posts")
        os.makedirs(site_path, exist_ok=True)

        filename = article.slug() + ".md"
        filepath = os.path.join(site_path, filename)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(article.to_hugo())

        return filepath
