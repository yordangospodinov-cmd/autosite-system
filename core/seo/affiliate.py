import random


AFFILIATE_MAP = {
    "linux": "https://example-affiliate.com/linux-tools",
    "docker": "https://example-affiliate.com/docker-hosting",
    "server": "https://example-affiliate.com/vps",
    "cpu": "https://example-affiliate.com/cpu-monitor",
    "network": "https://example-affiliate.com/network-tools"
}


def inject_affiliate_links(content, topics):
    """
    Real monetization injection layer
    """

    injected = content + "\n\n## 💰 Recommended Tools\n"

    used = set()

    for t in topics:
        for k, link in AFFILIATE_MAP.items():
            if k in t and k not in used:
                injected += f"- [{k.title()} Tool]({link})\n"
                used.add(k)

    if not used:
        injected += "- [General DevOps Tools](https://example-affiliate.com/devops)\n"

    return injected
