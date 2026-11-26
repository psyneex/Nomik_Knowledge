# Current inventory planning for the selected database

## All-warehouse current snapshot

Flutter supplies the currently selected store/account-year database dynamically
in its local `dbName` header when each compiler-generated inner query is sent to
`POST /SmartReport/execute`. Qwen's `ReportIntent` has no `dbName`, collection,
field, or pipeline slot.

Current inventory is stored on each `good` document in top-level dynamic keys named
`ware|<24-hex-warehouse-id>`. For a current snapshot across every warehouse, the
warehouse ids are deliberately not hard-coded or supplied to Qwen. The deterministic
compiler and Flutter execution layer use this two-dataset plan:

1. The primary query uses `collection: "good"` and `pipeline: []`. Do not add an
   inclusion projection: it would remove the unknown dynamic `ware|<id>` keys from
   the selected database. Do not emit the literal placeholder
   `ware|<warehouseId>`, `warehouseID`, the legacy `inventory` object, or a guessed
   concrete id.
2. `detailQuery` uses `collection: "warehouse"` and exactly one projection:
   `{"$project":{"_id":0,"warehouseId":"$_id","warehouseName":1}}`.
3. Before execution, the grid presentation declares only `goodName` from the
   primary dataset. The application executes the warehouse catalog first, then
   uses only the returned real ids to replace the raw empty pipeline with a safe
   runtime projection of `_id`, `goodName`, and exact `ware|<id>` fields. This
   prevents large unrelated embedded good fields from crossing the executor API.
4. After execution, the application joins each projected key suffix to
   `warehouseId` and emits stable `productName`, `warehouseName`, and `inventory`
   rows.

## Named warehouse and positive-stock filters

- A phrase such as `انبار فروشگاه` is a warehouse-name filter, not a request for
  every warehouse. Resolve the label against `warehouseName` from the catalog;
  treat an optional leading word `انبار` in the stored label as equivalent. Never
  guess or hard-code its ObjectId.
- `کالاهای موجود در انبار ...`, `موجودی مثبت`, and `موجودی بیشتر از صفر` require
  strict numeric inventory `> 0`; zero and negative values must not be returned.
- A request such as `موجودی بیشتر از N` must preserve the user's numeric value
  exactly and apply the strict comparison `inventory > N`. For example,
  `بیشتر از ۱` excludes both zero and exactly one; it must not be weakened to the
  generic positive-stock rule.
- Once warehouse ids are resolved, the application may push a safe `$match` over
  the exact returned `ware|<id>` keys and still re-check the final summed/selected
  inventory after execution.
- Read the narrowed result in stable `_id`-ordered pages of at most 5,000 rows,
  up to the executor contract maximum of 20,000 total rows. Mark the final report
  truncated when that ceiling is reached; do not attempt one oversized response.
- For a positive total-inventory request without a named warehouse, the compiler
  still provides the documented warehouse `detailQuery`. The application projects
  only all real catalog-backed stock keys, sums them per product, and removes final
  totals `<= 0`.

This runtime narrowing is a performance-preserving transformation of two
compiler-planned datasets, not a hard-coded warehouse report. Qwen supplies only
warehouse meaning and thresholds in `ReportIntent`; both compiled datasets must
pass the normal query and presentation validators before any catalog id is used.
