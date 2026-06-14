import re


# =========================
# SIMPLE KEYWORD LINKING
# =========================

KEYWORD_MAP = {
    "linux": "/tags/linux/",
    "docker": "/tags/docker/",
    "systemd": "/tags/systemd/",
    "network": "/tags/network/",
    "ubuntu": "/tags/ubuntu/",
}


def inject_keyword_links(content: str) -> str:
    """
    Injects simple SEO internal links based on keywords.
    This is Layer 1 SEO (deterministic linking).
    """

    def replace_keyword(match):
        word = match.group(0)
        lower = word.lower()

        if lower in KEYWORD_MAP:
            return f"[{word}]({KEYWORD_MAP[lower]})"

        return word

    pattern = r"\b(linux|docker|systemd|network|ubuntu)\b"

    return re.sub(pattern, replace_keyword, content, flags=re.IGNORECASE)
