from __future__ import annotations


def build_collection_catalog_text(node: dict) -> str:
    lines = [
        f"Collection: {node.get('collection', '')}",
        f"Purpose: {node.get('purpose', '')}",
        f"Reporting role: {node.get('reporting_role', '')}",
        "Stored fields:",
    ]
    for field in node.get("stored_fields", []):
        lines.append(
            f"- {field['field']} ({field['bson_type']}; {field['presence']}): "
            f"{field['meaning']} Source/relation: {field['value_source']}"
        )
    if node.get("runtime_fields"):
        lines.append(
            "Runtime/request-only/calculated fields (not safe stored match paths):"
        )
        for field in node["runtime_fields"]:
            lines.append(
                f"- {field['field']}: {field['meaning']} Source: {field['value_source']}"
            )
    for key, label in (
        ("important_rules", "Important reporting rules"),
        ("ai_query_rules", "AI query rules"),
    ):
        if node.get(key):
            lines.extend((f"{label}:", node[key]))
    return "\n".join(line for line in lines if line.strip())


def build_dynamic_collection_catalog_text(node: dict) -> str:
    return (
        f"Dynamic collection: {node.get('collection')}\n"
        f"Validated physical pattern: {node.get('collection_pattern')}\n\n"
        f"{node.get('raw_text', '')}"
    ).strip()


def build_enum_catalog_text(node: dict) -> str:
    lines = [f"Enum/convention: {node.get('enum', '')}"]
    for item in node.get("values", []):
        lines.append(
            f"- Stored value {item.get('value', '')}; name {item.get('name', '')}: "
            f"{item.get('meaning', '')}"
        )
    return "\n".join(lines)


def build_reference_catalog_text(node: dict) -> str:
    return (
        f"Reference document: {node.get('title', '')}\n"
        f"Section: {node.get('section', '')}\n\n"
        f"{node.get('raw_text', '')}"
    ).strip()


_BUILDERS = {
    "collection": build_collection_catalog_text,
    "dynamic_collection": build_dynamic_collection_catalog_text,
    "enum": build_enum_catalog_text,
    "reference": build_reference_catalog_text,
}


def build_catalog_text(node: dict) -> str:
    node_type = node.get("node_type", "")
    try:
        return _BUILDERS[node_type](node)
    except KeyError as exc:
        raise KeyError(f"No catalog-text builder for node_type {node_type!r}") from exc
