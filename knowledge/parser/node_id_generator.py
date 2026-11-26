import hashlib
import re
from pathlib import Path


def _slug(value: str) -> str:
    slug = re.sub(r"[^\w]+", "_", value, flags=re.UNICODE).strip("_").lower()
    return slug[:80] or hashlib.sha256(value.encode()).hexdigest()[:16]


def create_node_id(node: dict) -> str:
    node_type = node.get("node_type", "unknown")
    if node_type in {"collection", "dynamic_collection"}:
        return f"{node_type}:{node['collection']}"
    if node_type == "enum":
        return f"enum:{Path(node['source_file']).stem}:{_slug(node['enum'])}"
    if node_type == "reference":
        return (
            f"reference:{Path(node['source_file']).stem}:"
            f"{node.get('section_key') or _slug(node.get('section', 'overview'))}"
        )
    raise ValueError(f"Unsupported node_type: {node_type}")
