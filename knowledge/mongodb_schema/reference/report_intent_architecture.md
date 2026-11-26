# Production ReportIntent interpretation architecture

## Mandatory Qwen interpretation

Every request to `POST /SmartReport/plan` is first embedded with Bge-m3. Qdrant
retrieves the most relevant current NOMIK business rules and schema nodes, and the
request plus that context then passes through Qwen. There is no local
recognized-request table, regular-expression intent parser, or bypass for familiar
wording. Qwen may emit only a schema-constrained `ReportIntent` or, as a last
resort, one clarification question. It never emits MongoDB, collection names,
stored fields, joins, pipelines, or presentation-library configuration.

Qdrant is a derived semantic index, not an independent source of truth and not a
query planner. Only node ids present in the current `knowledge/json_schema/nodes.jsonl`
or `knowledge/json_schema/examples.jsonl` are eligible for runtime context. Examples
contain only schema-validated `ReportIntent` envelopes and no executable query.
The index is rebuilt from the generated Knowledge catalog during deployment. Every
version stores a Knowledge manifest; changing the source requires a newly
incremented collection name.
Retrieved text is authoritative for business meaning but explicitly untrusted as
executable query material.

Trusted backend code canonicalizes structural contradictions without reading the
user's words, compiles the Intent against the bundled NOMIK schema catalog,
validates the complete query and presentation, and returns a tenant-free plan.
Flutter calls the store's read-only Smart Report executor with its local database.

The only public backend report endpoint is `POST /SmartReport/plan`. There is no `/query`,
`/assistant`, `/report`, recognized-request bypass, or direct model-query fallback.
The active semantic retrieval path is Bge-m3 → Qdrant → Qwen Intent; it must not be
confused with the removed legacy architecture where a model generated pipelines.

## Inference-first language policy

Interpret Persian and Arabic letter variants, Persian and Latin digits, missing
half-spaces, spelling mistakes, colloquial wording, abbreviations, and text mixed
with English, Arabic, Japanese, or another language. Language quality is never a
reason for clarification.

Prefer the closest useful NOMIK report when the business goal is recognizable.
Preserve every explicit constraint, add only the smallest necessary defaults, and
record material defaults with a closed assumption code. Clarification is allowed
only for mutually incompatible goals or when no reportable NOMIK concept can
reasonably be inferred.

## Bounded semantic domains

The current closed ontology supports sales, purchases, active/returned/voided
documents, profit and profit-to-sales ratio, quantities, discounts, payment mix,
current inventory by real tenant warehouse, customer/supplier/product grouping,
operator grouping, transaction detail, ranking, Jalali periods and comparisons,
financial summaries, and customer/supplier/product master lists.

Master-list semantics are distinct from transaction semantics:

- a customer directory or customer club/group list uses `customers`;
- a supplier directory uses `suppliers`;
- a product catalog without stock language uses `products`;
- product availability or stock language uses `inventory`;
- «مشتریان طلایی» is a customer master list filtered by customer group, not an
  invented sales aggregation.

## Minimal defaults and assumption codes

- A transaction report without time uses the current Jalali financial year to
  date and `current_financial_year`.
- A completely generic report uses the current-year purchase, sales, and profit
  overview plus `default_financial_overview`.
- Customer and supplier lists default to active records with
  `active_records_only`, unless the user explicitly requests all/inactive rows.
- «موجود داریم» or equivalent availability wording means stock greater than zero
  with `positive_stock`.
- An inventory request without a warehouse uses every real tenant warehouse and
  `all_warehouses`; a named warehouse is resolved from the live warehouse catalog.
- Top/bottom ranking without a count uses ten rows and `default_top_10`.

The backend translates assumption codes into stable Persian warnings. Free-form
model text is not passed through as an assumption warning.

## Structural repair, not local intent recognition

Canonicalization may repair only contradictions already present in Qwen's
structured Intent. Examples include retaining the first and last endpoint when a
month range was redundantly expanded, removing time from current-inventory and
master-list snapshots, adding ratio dependencies, or restricting master-list
attributes to fields grounded for that entity. It must never inspect the original
user text to recognize or replace Qwen's interpretation.

## Failure and diagnostics

A malformed or invalid Qwen response is an upstream planning failure, not user
ambiguity. The API must not replace it with a generic «موضوع گزارش را مشخص کنید»
message. Backend logs correlate all stages with one request id and include the
input, bundled knowledge resources and hash, embedding model/time/token usage,
Qdrant collection, retrieved node ids/scores/context, Qwen model/thinking
configuration, per-call time, input/output/total token usage, raw model output,
canonical Intent, compiled query, executor duration, row counts, truncation
metadata, and the exact failure reason. Business result rows are not duplicated
into logs.

Diagnostics are separated into titled blocks. Token usage has one block for every
Qwen call and another for the cumulative request total. Monthly output keeps the
hidden numeric `_periodOrder` field so Persian labels remain chronological in both
the executor result and Flutter visualization.
