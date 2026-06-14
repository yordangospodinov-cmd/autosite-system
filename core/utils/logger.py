import os
from datetime import datetime

LOG_FILE = os.path.expanduser("~/autosite-system/logs/system.log")


def log(message: str):
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a") as f:
        f.write(f"[{timestamp}] {message}\n")

    print(f"[LOG] {message}")
