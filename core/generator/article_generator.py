import random
import re


TOPICS = [
    "linux performance tuning",
    "docker container debugging",
    "systemd service failures",
    "ubuntu server optimization",
    "network troubleshooting",
    "disk IO bottlenecks",
    "CPU high usage issues"
]


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    text = re.sub(r"\s+", "-", text)
    return text.strip("-")


def generate_article(site=None, topic=None):
    """
    FULL FIXED GENERATOR
    compatible with autopilot + semantic engine
    """

    chosen_topic = topic or random.choice(TOPICS)

    title = f"{chosen_topic.title()} - Complete Linux Guide"

    content = f"""
# {title}

Site: **{site}**

---

## Introduction
This article is part of an automated SEO system focusing on {chosen_topic}.

---

## Problem Overview
Systems often face issues related to {chosen_topic}. These can cause performance degradation, instability, or downtime.

---

## Root Causes
- Misconfiguration
- Resource exhaustion
- Poor monitoring
- Incorrect defaults

---

## Solutions

### 1. Diagnostics
Use system tools to inspect the issue:
- top / htop
- journalctl
- iostat
- df -h

### 2. Fixes
- Restart affected services
- Optimize configuration
- Clean up system resources

### 3. Prevention
- Monitoring
- Alerts
- Logging strategy

---

## Conclusion
Understanding {chosen_topic} improves system reliability and performance.
"""

    return {
        "title": title,
        "slug": slugify(title),
        "content": content,
        "topics": [chosen_topic]
    }
