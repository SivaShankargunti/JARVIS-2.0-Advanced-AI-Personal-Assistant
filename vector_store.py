import json
import os
from datetime import datetime

MEMORY_FILE = "memory/memories.json"

def _load_memories() -> list:
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def _save_memories(memories: list):
    os.makedirs("memory", exist_ok=True)
    with open(MEMORY_FILE, "w") as f:
        json.dump(memories, f, indent=2)

def save_memory(content: str, metadata: dict = {}):
    """Save a memory entry."""
    memories = _load_memories()
    entry = {
        "content": content,
        "timestamp": datetime.now().isoformat(),
        "metadata": metadata
    }
    memories.append(entry)
    # Keep last 100 memories
    if len(memories) > 100:
        memories = memories[-100:]
    _save_memories(memories)

def recall_memory(query: str, n: int = 3) -> list:
    """Simple keyword-based memory recall."""
    memories = _load_memories()
    if not memories:
        return []

    query_words = set(query.lower().split())
    scored = []

    for mem in memories:
        content = mem["content"].lower()
        score = sum(1 for word in query_words if word in content)
        if score > 0:
            scored.append((score, mem["content"]))

    scored.sort(reverse=True)
    return [m[1] for m in scored[:n]]

def get_all_memories() -> list:
    """Return all stored memories."""
    return _load_memories()

def clear_memories():
    """Clear all memories."""
    _save_memories([])
