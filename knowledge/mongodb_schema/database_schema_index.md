# Nomik MongoDB schema documentation index (V2)

This knowledge tree documents 64 fixed collections and the dynamic
`ware_docs_<warehouseId>` family. The authoritative fixed-name list is
[`reference/mcn_collection_names.md`](reference/mcn_collection_names.md).

## Mandatory references

- [`reference/report_intent_architecture.md`](reference/report_intent_architecture.md) — closed Qwen Intent and deterministic compiler architecture.
- [`reference/smart_report_run_api_contract.md`](reference/smart_report_run_api_contract.md) — exact public Flutter request/response contract.
- [`reference/smart_report_api_contract.md`](reference/smart_report_api_contract.md) — executable inner query, Extended JSON, limits, and blocked operators.
- [`reference/query_planning_and_performance.md`](reference/query_planning_and_performance.md) — root selection, aggregation grain, and lookup discipline.
- [`reference/current_indexes.md`](reference/current_indexes.md) — indexes explicitly created by current service code.
- [`reference/relationships.md`](reference/relationships.md) — exact joins and polymorphic relations.
- [`reference/non_collection_models.md`](reference/non_collection_models.md) — models that must not be queried as collections.
- [`dynamic_collections/ware_docs_dynamic_schema.md`](dynamic_collections/ware_docs_dynamic_schema.md) — warehouse movement naming and fields.
- [`reference/source_audit.md`](reference/source_audit.md) — evidence and scope of V2.

## Schema groups

- `collections/`: one AI-facing Markdown schema for every fixed physical collection.
- `dynamic_collections/`: validated dynamic collection families.
- `enums/`: stored numeric/string enums and reporting conventions.
- `reference/`: API, presentation, relationship, index, planning, and audit contracts.
- `knowledge/parser/generate_examples.py`: curated semantic ReportIntent examples;
  it contains no executable MongoDB query and validates every example against the
  ReportIntent schema.

The catalog is generated directly from these collection, enum, and reference
documents. Generated schema nodes and semantic examples are stored in
`knowledge/json_schema/` and used to build the versioned Qdrant index.
