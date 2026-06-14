from datetime import datetime
import re


class Article:
    def __init__(self, title, content, tags=None, site="site1-linux"):
        self.title = title
        self.content = content
        self.tags = tags or []
        self.site = site
        self.date = datetime.now()

    # ---------------------------
    # SEO HELPERS
    # ---------------------------
    def seo_description(self):
        return f"Step-by-step Linux troubleshooting guide about {self.title.lower()}."

    def seo_keywords(self):
        base = ["linux", "troubleshooting", "how-to"]
        return base + (self.tags if self.tags else [])

    # ---------------------------
    # SLUG GENERATOR
    # ---------------------------
    def slug(self):
        slug = self.title.lower()
        slug = re.sub(r'[^a-z0-9\s-]', '', slug)
        slug = re.sub(r'\s+', '-', slug)
        return slug.strip("-")

    # ---------------------------
    # INTERNAL LINKS (safe import)
    # ---------------------------
    def internal_links(self):
        try:
            from core.seo.linking_engine import generate_internal_links
            return generate_internal_links(self)
        except Exception:
            return []

    # ---------------------------
    # HUGO EXPORT
    # ---------------------------
    def to_hugo(self):
        description = self.seo_description()
        keywords = self.seo_keywords()
        links = self.internal_links()

        frontmatter = f"""---
title: "{self.title}"
date: {self.date.strftime('%Y-%m-%dT%H:%M:%S')}
draft: false
description: "{description}"
keywords: {keywords}
tags: {self.tags}
slug: "{self.slug()}"
---

"""

        content = self.content

        # ---------------------------
        # INTERNAL LINKS BLOCK
        # ---------------------------
        if links:
            content += "\n\n## Related Articles\n"
            for link in links:
                content += f"- {link}\n"

        return frontmatter + content
