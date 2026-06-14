import json
import os

GRAPH_PATH = "core/schema/graph_db.jsonl"


# =========================
# LOAD GRAPH
# =========================

def load_graph():
    if not os.path.exists(GRAPH_PATH):
        return []

    graph = []

    with open(GRAPH_PATH, "r", encoding="utf-8") as f:
        for line in f:
            try:
                graph.append(json.loads(line))
            except:
                continue

    return graph


# =========================
# SAVE NODE
# =========================

def save_to_graph(node):
    os.makedirs(os.path.dirname(GRAPH_PATH), exist_ok=True)

    with open(GRAPH_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(node, ensure_ascii=False) + "\n")
