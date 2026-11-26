from __future__ import annotations

import json
import re
from collections import defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Optional

try:
    from .catalog_text import build_catalog_text
    from .node_id_generator import create_node_id
except ImportError:
    from catalog_text import build_catalog_text
    from node_id_generator import create_node_id


KNOWLEDGE_DIR = Path(__file__).resolve().parents[1]
SCHEMA_DIR = KNOWLEDGE_DIR / "mongodb_schema"
OUTPUT_FILE = KNOWLEDGE_DIR / "json_schema" / "nodes.jsonl"
RELATIONSHIPS_FILE = KNOWLEDGE_DIR / "json_schema" / "relationships.json"


@dataclass
class Field:
    field: str
    bson_type: str
    presence: str
    value_source: str
    meaning: str


@dataclass
class Relationship:
    from_collection: str
    from_field: str
    to_collection: str
    to_field: str


def _clean_markdown(value: str) -> str:
    return value.strip().strip("`").strip().replace(r"\|", "|")


def _slug(value: str) -> str:
    value = re.sub(r"[^\w]+", "_", value, flags=re.UNICODE).strip("_").lower()
    return value[:80] or "overview"


def _table_parts(line: str) -> list[str]:
    if not line.strip().startswith("|"):
        return []
    return [
        _clean_markdown(part)
        for part in re.split(r"(?<!\\)\|", line.strip().strip("|"))
    ]


def _is_separator(parts: list[str]) -> bool:
    return not parts or all(re.fullmatch(r":?-{3,}:?", part or "") for part in parts)


class SchemaParser:
    """Parse NOMIK Markdown knowledge into the deployable report catalog."""

    _COLLECTION_RE = re.compile(r"^#\s+`([^`]+)`\s+collection\s*$", re.I | re.M)
    _DYNAMIC_RE = re.compile(r"^#\s+Dynamic.+?`(ware_docs_<warehouseId>)`", re.I | re.M)
    _RELATION_RE = re.compile(r"^`?([a-z][\w]*)`?\.`?([A-Za-z_][\w.]*)`?$")

    def _metadata(self, text: str) -> dict[str, str]:
        metadata: dict[str, str] = {}
        for label, key in (
            ("Purpose", "purpose"),
            ("Primary model/source", "primary_model_source"),
            ("Reporting role", "reporting_role"),
            ("Source", "source"),
        ):
            match = re.search(
                rf"^\*\*{re.escape(label)}:\*\*\s*(.+)$", text, re.I | re.M
            )
            if match:
                metadata[key] = match.group(1).strip()
        return metadata

    def _relationship(self, collection: str, field: Field) -> Optional[Relationship]:
        source = field.value_source.strip()
        match = self._RELATION_RE.fullmatch(source)
        if not match:
            return None
        return Relationship(collection, field.field, match.group(1), match.group(2))

    def _fields(self, text: str) -> tuple[list[Field], list[Field], list[Relationship]]:
        stored: list[Field] = []
        runtime: list[Field] = []
        relationships: list[Relationship] = []
        section: Optional[str] = None
        collection_match = self._COLLECTION_RE.search(text)
        dynamic_match = self._DYNAMIC_RE.search(text)
        collection = (
            collection_match.group(1)
            if collection_match
            else dynamic_match.group(1)
            if dynamic_match
            else "unknown"
        )

        for line in text.splitlines():
            stripped = line.strip()
            if re.match(r"^##\s+Stored fields", stripped, re.I):
                section = "stored"
                continue
            if re.match(r"^##\s+(Runtime|Report)", stripped, re.I):
                section = "runtime"
                continue
            if stripped.startswith("## "):
                section = None
                continue
            if section is None:
                continue

            parts = _table_parts(stripped)
            if _is_separator(parts) or not parts or parts[0].lower() == "field":
                continue
            if section == "stored" and len(parts) >= 5:
                field = Field(*parts[:5])
                stored.append(field)
                relation = self._relationship(collection, field)
                if relation:
                    relationships.append(relation)
            elif section == "runtime" and len(parts) >= 5:
                runtime.append(Field(*parts[:5]))
            elif section == "runtime" and len(parts) >= 3:
                runtime.append(
                    Field(parts[0], "runtime", "runtime", parts[1], parts[2])
                )
        return stored, runtime, relationships

    def parse_collection(self, path: Path) -> dict:
        text = path.read_text(encoding="utf-8")
        match = self._COLLECTION_RE.search(text)
        if not match:
            raise ValueError(f"Invalid V2 collection heading: {path}")
        stored, runtime, relationships = self._fields(text)
        metadata = self._metadata(text)
        return {
            "node_type": "collection",
            "collection": match.group(1),
            "source_file": str(path.relative_to(SCHEMA_DIR)),
            **metadata,
            "stored_field_names": [field.field for field in stored],
            "runtime_field_names": [field.field for field in runtime],
            "stored_fields": [asdict(field) for field in stored],
            "runtime_fields": [asdict(field) for field in runtime],
            "relationships": [asdict(item) for item in relationships],
            "relationship_count": len(relationships),
            "important_rules": self._section_text(text, "Important reporting rules"),
            "ai_query_rules": self._section_text(text, "AI query rules"),
        }

    def parse_dynamic_collection(self, path: Path) -> dict:
        text = path.read_text(encoding="utf-8")
        match = self._DYNAMIC_RE.search(text)
        if not match:
            raise ValueError(f"Invalid dynamic collection heading: {path}")
        stored, runtime, relationships = self._fields(text)
        return {
            "node_type": "dynamic_collection",
            "collection": match.group(1),
            "collection_pattern": "ware_docs_<24-character warehouse ObjectId>",
            "source_file": str(path.relative_to(SCHEMA_DIR)),
            "is_dynamic": True,
            "stored_field_names": [field.field for field in stored],
            "runtime_field_names": [field.field for field in runtime],
            "stored_fields": [asdict(field) for field in stored],
            "runtime_fields": [asdict(field) for field in runtime],
            "relationships": [asdict(item) for item in relationships],
            "raw_text": text.strip(),
        }

    @staticmethod
    def _section_text(text: str, heading: str) -> str:
        match = re.search(
            rf"^##\s+{re.escape(heading)}\s*$\n(.*?)(?=^##\s|\Z)",
            text,
            re.I | re.M | re.S,
        )
        return match.group(1).strip() if match else ""

    def parse_enums(self, path: Path) -> list[dict]:
        text = path.read_text(encoding="utf-8")
        title_match = re.search(r"^#\s+(.+)$", text, re.M)
        title = _clean_markdown(title_match.group(1)) if title_match else path.stem
        sections = self._split_h2(text)
        first_h2 = re.search(r"^##\s+", text, re.M)
        preamble = text[: first_h2.start()].strip() if first_h2 else text.strip()
        candidates = ([(title, preamble)] if preamble else []) + sections
        nodes: list[dict] = []
        for section_title, section_text in candidates:
            values: list[dict[str, str]] = []
            for line in section_text.splitlines():
                parts = _table_parts(line)
                if _is_separator(parts) or len(parts) < 2:
                    continue
                if parts[0].lower() in {"value", "stored string", "field"}:
                    continue
                values.append(
                    {
                        "value": parts[0],
                        "name": parts[1] if len(parts) > 2 else parts[0],
                        "meaning": " | ".join(parts[1:]),
                    }
                )
            if values:
                nodes.append(
                    {
                        "node_type": "enum",
                        "enum": _clean_markdown(section_title),
                        "source_file": str(path.relative_to(SCHEMA_DIR)),
                        "values": values,
                        "raw_text": section_text.strip(),
                    }
                )
        return nodes or [
            {
                "node_type": "reference",
                "category": "enum_conventions",
                "title": title,
                "section": title,
                "source_file": str(path.relative_to(SCHEMA_DIR)),
                "raw_text": text.strip(),
            }
        ]

    @staticmethod
    def _split_h2(text: str) -> list[tuple[str, str]]:
        matches = list(re.finditer(r"^##\s+(.+)$", text, re.M))
        return [
            (
                _clean_markdown(match.group(1)),
                text[
                    match.start() : matches[index + 1].start()
                    if index + 1 < len(matches)
                    else len(text)
                ].strip(),
            )
            for index, match in enumerate(matches)
        ]

    def parse_reference(self, path: Path) -> list[dict]:
        text = path.read_text(encoding="utf-8")
        title_match = re.search(r"^#\s+(.+)$", text, re.M)
        title = _clean_markdown(title_match.group(1)) if title_match else path.stem
        sections = self._split_h2(text)
        first_h2 = re.search(r"^##\s+", text, re.M)
        preamble = text[: first_h2.start()].strip() if first_h2 else text.strip()
        if sections and preamble:
            sections.insert(0, ("Overview", preamble))
        elif not sections:
            sections = [(title, text)]
        return [
            {
                "node_type": "reference",
                "category": path.parent.name,
                "title": title,
                "section": section,
                "section_key": _slug(section),
                "source_file": str(path.relative_to(SCHEMA_DIR)),
                "raw_text": body,
            }
            for section, body in sections
        ]

    def parse(self, path: Path) -> list[dict]:
        text = path.read_text(encoding="utf-8")
        if self._COLLECTION_RE.search(text):
            return [self.parse_collection(path)]
        if self._DYNAMIC_RE.search(text):
            return [self.parse_dynamic_collection(path)]
        if path.parent.name == "enums":
            return self.parse_enums(path)
        return self.parse_reference(path)


def main() -> None:
    parser = SchemaParser()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    counts: defaultdict[str, int] = defaultdict(int)
    nodes: list[dict] = []
    errors: list[str] = []

    for path in sorted(SCHEMA_DIR.rglob("*.md")):
        try:
            parsed = parser.parse(path)
            for node in parsed:
                node["catalog_text"] = build_catalog_text(node)
                node["node_id"] = create_node_id(node)
                nodes.append(node)
                counts[node["node_type"]] += 1
        except Exception as exc:
            errors.append(f"{path.relative_to(SCHEMA_DIR)}: {exc}")

    if errors:
        raise RuntimeError("Schema parsing failed:\n" + "\n".join(errors))

    with OUTPUT_FILE.open("w", encoding="utf-8") as output:
        for node in nodes:
            output.write(json.dumps(node, ensure_ascii=False) + "\n")

    fixed_collections = {
        node["collection"] for node in nodes if node["node_type"] == "collection"
    }
    relationships = []
    seen_relationships = set()
    for node in nodes:
        if node["node_type"] not in {"collection", "dynamic_collection"}:
            continue
        for relationship in node.get("relationships", []):
            if relationship["to_collection"] not in fixed_collections:
                continue
            key = tuple(
                relationship[name]
                for name in (
                    "from_collection",
                    "from_field",
                    "to_collection",
                    "to_field",
                )
            )
            if key in seen_relationships:
                continue
            seen_relationships.add(key)
            relationships.append({**relationship, "source_file": node["source_file"]})
    relationships.sort(
        key=lambda item: (
            item["from_collection"],
            item["from_field"],
            item["to_collection"],
            item["to_field"],
        )
    )
    RELATIONSHIPS_FILE.write_text(
        json.dumps(relationships, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Total nodes: {len(nodes)}")
    for node_type, count in sorted(counts.items()):
        print(f"  {node_type}: {count}")
    print(f"  relationships.json: {len(relationships)} relationships written")
    try:
        from .generate_examples import generate_examples
    except ImportError:
        from generate_examples import generate_examples
    examples = generate_examples()
    print(f"  examples.jsonl: {len(examples)} semantic Intent examples written")


if __name__ == "__main__":
    main()
