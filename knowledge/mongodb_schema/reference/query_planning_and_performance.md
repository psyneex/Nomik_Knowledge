# Deterministic query planning and performance rules

## Current architecture

`POST /SmartReport/plan` always sends the user's natural-language request to Qwen.
Qwen may return only the closed business-level `ReportIntent`; it never produces a
collection, field, MongoDB operator, pipeline, or presentation object. The backend
first uses Bge-m3/Qdrant to retrieve relevant current Knowledge, then the compiler
maps Qwen's Intent to this schema catalog and creates every executable query
deterministically. There is no recognized-request parser, direct model-authored
query path, or rollback planner. Vector retrieval supplies semantic context only.

## Core planning algorithm

1. Validate the closed Intent and determine one result grain.
2. Select active, returned, or voided physical document families from the Intent.
3. Resolve every field and relationship through the bundled catalog.
4. Choose the root collection using the strongest native filters.
5. Apply date and other selective native predicates in the first possible `$match`.
6. Add only the lookups needed for requested metrics, filters, or display names.
7. Reduce rows before decorative enrichment whenever semantics permit.
8. Project stable human-facing aliases and only required internal sort keys.
9. Validate collections, fields, stages, dates, formulas, aliases, and presentation.
10. Return only the validated read-only plan to Flutter for local execution.

## Header/detail root selection

| Native constraint | Preferred root | Reason |
|---|---|---|
| Header id, document number, invoice number | Header | Exact selective header predicate |
| Date, customer/supplier, user, POS, document state | Header | Filter before detail fan-out |
| Exact product/line predicate without a stronger header constraint | Detail | Reduce native detail rows first |
| Header totals only | Header | No detail lookup unless the metric requires it |
| Product rows inside a dated transaction period | Header | Apply period first, then join details |

For profit, `saleDetail.profit` is authoritative. A header-period profit report
starts from `saleHeader`, applies the date filter, and uses a correlated detail
lookup that groups immediately to one profit value per invoice. Never use sparse
`saleHeader.totalProfit` as the reporting source.

## Never begin with avoidable enrichment

Do not look up partners, users, products, groups, banks, warehouses, or POS names
across an unfiltered fact collection. Resolve or apply selective predicates first.
Do not add a display-name lookup unless that name is requested or needed to
resolve a filter.

## Jalali ranges and chronological ordering

All stored-date filters use exact half-open UTC ranges derived from Tehran's
business calendar. Named Jalali month series must not use Gregorian `$month` or
`$dateToString` bucketing.

The compiler classifies each date using the grounded Jalali month ranges and
emits:

- `period`: Persian display label;
- `_periodOrder`: numeric oldest-to-newest key.

MongoDB sorts by the numeric group order before projection. `_periodOrder`
remains in each response row as a hidden UI sort key, while it is omitted from
declared grid columns. Both chart sorting and grid metadata reference this key so
Flutter never alphabetically reorders Persian month names.

## Inventory planning

Current inventory is a snapshot, not a transaction-period query. The authoritative
stock values are flat `good` fields matching `ware|<24-hex-warehouse-id>`.
The compiler requests the `warehouse` catalog, and Flutter normalization maps the
real selected-database keys to `productName`, `warehouseName`, and `inventory`.
Never use the nested `good.inventory` object, a guessed warehouse id, or a literal
placeholder key.

When a warehouse name is requested, resolve it against the selected tenant
database. Apply positive-stock and other thresholds before returning normalized
rows. Inventory paging remains bounded.

## Lookup requirements

- Join exact BSON types only.
- Use documented relationships from the bundled catalog.
- Prefer direct equality lookup when no inner filtering is needed.
- Otherwise filter and narrowly project inside the lookup pipeline.
- Avoid repeated lookups to the same collection.
- Never materialize a full detail array when an immediate aggregate is sufficient.

## Aggregation correctness

- Preserve the requested grain.
- Never multiply header totals after detail unwind.
- Sum only additive measures and use `$first` for invariant header fields.
- Treat missing historical numeric fields explicitly.
- Never add cached header totals to their corresponding detail totals.
- Derived ratios must use compatible grains and zero-safe `$cond` logic.
- Do not sort or limit until the requested aggregation grain exists.

## Presentation-aware output

- Detail and directory requests use narrow grid rows.
- Time/category reports return already aggregated chart-ready rows.
- Ranking uses the requested measure, direction, and exact Top N.
- Every declared presentation field must exist in the compiled output.
- Internal keys begin with `_` so Flutter does not expose them as columns.
- A truncated primary chart/KPI result is invalid; bounded detail truncation must
  be disclosed in warnings.

## Read-only and performance boundary

The compiled-query validator blocks write/admin/code operators, sensitive fields,
unknown collections, unknown stored fields, invalid lookups, unsafe dynamic keys,
and unbounded options. `allowDiskUse` is only an operational safeguard; early
filtering and correct indexes remain mandatory. Validate expensive new report
families with `explain("executionStats")` against production-like cardinality
before enabling them.
