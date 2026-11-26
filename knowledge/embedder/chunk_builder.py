from __future__ import annotations

from typing import Any


def _base_payload(node: dict[str, Any], text: str) -> dict[str, Any]:
    payload = {
        "chunk_id": node["node_id"],
        "node_id": node["node_id"],
        "node_type": node["node_type"],
        "text": text.strip(),
        "meta": {},
    }
    for field in (
        "collection",
        "source_file",
        "tags",
        "is_dynamic",
        "title",
        "section",
    ):
        if field in node:
            payload[field] = node[field]
    return payload


def _collection_text(node: dict[str, Any]) -> str:
    fields = "\n\n".join(
        f"Field: {field.get('field', '')}\n"
        f"BSON/logical type: {field.get('bson_type', '')}\n"
        f"Presence: {field.get('presence', '')}\n"
        f"Relation/value source: {field.get('value_source', '')}\n"
        f"Meaning: {field.get('meaning', '')}"
        for field in node.get("stored_fields", [])
    )
    return f"Collection: {node.get('collection', '')}\n\n{fields}".strip()


def build_chunks(nodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Convert the closed catalog into stable, one-point-per-node chunks."""
    chunks: list[dict[str, Any]] = []
    for node in nodes:
        node_type = node.get("node_type")
        if node_type in {"collection", "dynamic_collection"}:
            text = _collection_text(node)
        elif node_type == "example":
            text = str(node.get("catalog_text") or "")
        else:
            text = str(node.get("catalog_text") or node.get("raw_text") or "")
        if text.strip():
            payload = _base_payload(node, text)
            if node_type == "example" and isinstance(node.get("embed_text"), str):
                payload["embed_text"] = node["embed_text"]
            chunks.append(payload)
    return chunks
