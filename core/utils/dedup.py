import hashlib
import os


def get_hash(content: str):
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def is_duplicate(file_path: str, new_content: str) -> bool:
    """
    True = already exists with same content
    """

    if not os.path.exists(file_path):
        return False

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            existing = f.read()
    except:
        return False

    return get_hash(existing) == get_hash(new_content)


def file_fingerprint(file_path: str):
    if not os.path.exists(file_path):
        return None

    with open(file_path, "r", encoding="utf-8") as f:
        return get_hash(f.read())
