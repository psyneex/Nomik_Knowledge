from __future__ import annotations

import asyncio
from collections import defaultdict
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import urlparse
import uuid
import warnings

import httpx
from dotenv import load_dotenv
from openai import AsyncOpenAI
from qdrant_client import QdrantClient
from qdrant_client.http.models import ExtendedPointId
from qdrant_client.models import Distance, PointIdsList, PointStruct, VectorParams

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if __package__:
    from .chunk_builder import build_chunks
else:
    sys.path.insert(0, str(PROJECT_ROOT))
    from knowledge.embedder.chunk_builder import build_chunks

load_dotenv(PROJECT_ROOT / ".env")

COLLECTION_NAME = os.getenv("KNOWLEDGE_COLLECTION", "nomikdb_v42")
EMBEDDING_URL = os.getenv("ARVANCLOUD_EMBEDDING_URL")
EMBEDDING_API = os.getenv("ARVANCLOUD_API")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "Bge-m3")
QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
QDRANT_API = os.getenv("QDRANT_API") or None
QDRANT_TIMEOUT_SECONDS = int(os.getenv("QDRANT_TIMEOUT_SECONDS", "10"))

EMBEDDING_DIMENSION = 1024
MAX_EMBED_CHARS = 7_500
EMBEDDING_MAX_ATTEMPTS = 12
COLLECTION_NAME_PATTERN = re.compile(r"^nomikdb_v([1-9][0-9]*)$")


def _load_jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def _load_json(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as file:
        value = json.load(file)
    if not isinstance(value, list):
        raise ValueError(f"Expected a JSON array in {path}")
    return value


def _build_graph(relationships: list[dict]) -> dict[str, list[dict]]:
    graph: dict[str, list[dict]] = defaultdict(list)
    for relation in relationships:
        graph[relation["from_collection"]].append(
            {
                "from_field": relation["from_field"],
                "to_collection": relation["to_collection"],
                "to_field": relation["to_field"],
            }
        )
    return graph


def _collection_version(name: str) -> int | None:
    match = COLLECTION_NAME_PATTERN.fullmatch(name)
    return int(match.group(1)) if match else None


def _knowledge_manifest(chunks: list[dict], relationships: list[dict]) -> str:
    canonical = {
        "chunks": [
            {
                "chunk_id": chunk["chunk_id"],
                "node_id": chunk["node_id"],
                "node_type": chunk["node_type"],
                "source_file": chunk.get("source_file"),
                "text": chunk["text"],
                "embed_text": chunk.get("embed_text"),
            }
            for chunk in sorted(chunks, key=lambda item: item["chunk_id"])
        ],
        "relationships": sorted(
            relationships,
            key=lambda item: (
                item["from_collection"],
                item["from_field"],
                item["to_collection"],
                item["to_field"],
            ),
        ),
    }
    serialized = json.dumps(
        canonical,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(serialized).hexdigest()


def _validate_target_version(target_name: str, collection_names: set[str]) -> int:
    target_version = _collection_version(target_name)
    if target_version is None:
        raise RuntimeError(
            "KNOWLEDGE_COLLECTION must use a versioned name such as nomikdb_v42"
        )
    existing_versions = [
        version
        for name in collection_names
        if (version := _collection_version(name)) is not None
    ]
    if target_name not in collection_names and existing_versions:
        latest_version = max(existing_versions)
        if target_version <= latest_version:
            raise RuntimeError(
                f"Refusing to create {target_name}: latest existing version is "
                f"nomikdb_v{latest_version}. Increment KNOWLEDGE_COLLECTION first."
            )
    return target_version


def _validate_existing_manifest(
    collection_name: str,
    existing: dict[str, dict],
    manifest: str,
) -> None:
    if not existing:
        return
    stored_manifests = {
        payload.get("knowledge_manifest") for payload in existing.values()
    }
    if stored_manifests != {manifest}:
        raise RuntimeError(
            f"Refusing to modify existing {collection_name}: its Knowledge "
            "manifest differs or predates manifest tracking. Increment "
            "KNOWLEDGE_COLLECTION and rerun."
        )


async def _wait_for_qdrant(client: QdrantClient) -> None:
    last_error: Exception | None = None
    for attempt in range(1, 31):
        try:
            await asyncio.to_thread(client.get_collections)
            return
        except Exception as exc:  # pragma: no cover - exercised by Docker startup
            last_error = exc
            print(f"Waiting for Qdrant ({attempt}/30): {type(exc).__name__}")
            await asyncio.sleep(2)
    raise RuntimeError("Qdrant did not become ready") from last_error


async def _create_embedding(client: AsyncOpenAI, text: str) -> list[float]:
    last_error: Exception | None = None
    for attempt in range(1, EMBEDDING_MAX_ATTEMPTS + 1):
        try:
            response = await client.embeddings.create(
                model=EMBEDDING_MODEL,
                input=text[:MAX_EMBED_CHARS],
            )
        except Exception as exc:
            last_error = exc
            if attempt == EMBEDDING_MAX_ATTEMPTS:
                break
            delay = min(2 ** (attempt - 1), 30)
            print(
                f"Embedding retry in {delay}s "
                f"({attempt}/{EMBEDDING_MAX_ATTEMPTS}): {type(exc).__name__}"
            )
            await asyncio.sleep(delay)
            continue

        if not response.data:
            raise ValueError("Embedding service returned no embedding data")
        vector = response.data[0].embedding
        if len(vector) != EMBEDDING_DIMENSION:
            raise ValueError(
                f"Expected an embedding with {EMBEDDING_DIMENSION} dimensions, "
                f"received {len(vector)}"
            )
        return vector
    raise RuntimeError("Embedding service did not return a vector") from last_error


async def upsert() -> QdrantClient:
    if not EMBEDDING_URL or not EMBEDDING_API:
        raise RuntimeError("Embedding URL and ARVANCLOUD_API are required")

    knowledge_dir = Path(__file__).resolve().parents[1]
    nodes = _load_jsonl(knowledge_dir / "json_schema" / "nodes.jsonl")
    examples = _load_jsonl(knowledge_dir / "json_schema" / "examples.jsonl")
    relationships = _load_json(knowledge_dir / "json_schema" / "relationships.json")
    graph = _build_graph(relationships)
    chunks = build_chunks([*nodes, *examples])
    manifest = _knowledge_manifest(chunks, relationships)
    print(f"Target collection: {COLLECTION_NAME}")
    print(f"Knowledge manifest: {manifest}")
    print(
        f"Source nodes: {len(nodes)} schema/reference + "
        f"{len(examples)} semantic examples = {len(chunks)} points"
    )

    with warnings.catch_warnings():
        if urlparse(QDRANT_URL).hostname in {"localhost", "127.0.0.1", "qdrant"}:
            warnings.filterwarnings(
                "ignore",
                message="Api key is used with an insecure connection.",
            )
        qdrant = QdrantClient(
            url=QDRANT_URL,
            api_key=QDRANT_API,
            timeout=QDRANT_TIMEOUT_SECONDS,
            check_compatibility=False,
        )
    await _wait_for_qdrant(qdrant)
    collection_names = {item.name for item in qdrant.get_collections().collections}
    _validate_target_version(COLLECTION_NAME, collection_names)
    if COLLECTION_NAME not in collection_names:
        qdrant.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=EMBEDDING_DIMENSION,
                distance=Distance.COSINE,
            ),
        )

    existing: dict[str, dict] = {}
    existing_ids: dict[str, ExtendedPointId] = {}
    offset = None
    while True:
        stored_points, offset = qdrant.scroll(
            collection_name=COLLECTION_NAME,
            limit=1_000,
            offset=offset,
            with_payload=True,
            with_vectors=False,
        )
        existing.update(
            {str(point.id): point.payload or {} for point in stored_points}
        )
        existing_ids.update({str(point.id): point.id for point in stored_points})
        if offset is None:
            break

    _validate_existing_manifest(COLLECTION_NAME, existing, manifest)
    active_ids = {
        str(uuid.uuid5(uuid.NAMESPACE_DNS, chunk["chunk_id"])) for chunk in chunks
    }
    stale_ids = sorted(set(existing) - active_ids)

    embedding_client = AsyncOpenAI(
        base_url=EMBEDDING_URL,
        api_key=EMBEDDING_API,
        http_client=httpx.AsyncClient(
            timeout=httpx.Timeout(connect=10, read=120, write=30, pool=10)
        ),
        max_retries=0,
    )
    changed = 0
    try:
        for index, chunk in enumerate(chunks, start=1):
            point_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, chunk["chunk_id"]))
            collection = chunk.get("collection")
            joins = graph.get(collection, []) if isinstance(collection, str) else []
            payload: dict = {
                "node_id": chunk["node_id"],
                "chunk_id": chunk["chunk_id"],
                "node_type": chunk["node_type"],
                "collection": chunk.get("collection"),
                "chunk_type": chunk.get("chunk_type"),
                "source_file": chunk.get("source_file", "unknown"),
                "tags": chunk.get("tags", []),
                "is_dynamic": chunk.get("is_dynamic", False),
                "text": chunk["text"],
                "knowledge_manifest": manifest,
            }
            if chunk["node_type"] == "collection":
                payload["linked_collections"] = sorted(
                    {join["to_collection"] for join in joins}
                )
                payload["joins"] = joins
            if existing.get(point_id) == payload:
                print(f"[{index}/{len(chunks)}] unchanged")
                continue
            vector = await _create_embedding(
                embedding_client,
                chunk.get("embed_text") or chunk["text"],
            )
            qdrant.upsert(
                collection_name=COLLECTION_NAME,
                points=[PointStruct(id=point_id, vector=vector, payload=payload)],
                wait=True,
            )
            changed += 1
            print(
                f"[{index}/{len(chunks)}] indexed "
                f"{chunk['chunk_id']} ({chunk['node_type']})"
            )
    finally:
        await embedding_client.close()

    if stale_ids:
        qdrant.delete(
            collection_name=COLLECTION_NAME,
            points_selector=PointIdsList(
                points=[existing_ids[point_id] for point_id in stale_ids]
            ),
            wait=True,
        )

    info = qdrant.get_collection(COLLECTION_NAME)
    print(f"Updated points: {changed}")
    print(f"Total points: {info.points_count}")
    return qdrant


if __name__ == "__main__":
    asyncio.run(upsert())
