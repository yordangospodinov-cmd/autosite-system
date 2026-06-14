import os
from datetime import datetime


# =========================
# HUGO PUBLISHER
# =========================

def publish_article(site, article):
    """
    Writes markdown file into Hugo structure.
    """

    base_path = f"sites/{site}/content/posts"

    os.makedirs(base_path, exist_ok=True)

    file_path = os.path.join(base_path, f"{article['slug']}.md")

    content = f"""---
title: "{article['title']}"
date: {datetime.utcnow().isoformat()}
draft: false
slug: "{article['slug']}"
---

{article['content']}
"""

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"[PUBLISH] {file_path}")
