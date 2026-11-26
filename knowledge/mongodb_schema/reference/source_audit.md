# Source audit and documentation scope

V2 was rebuilt from the current repository source rather than copied from V1. The audit used the serialization/deserialization code in `nomik_models`, the `MCN` and `DocType` declarations, collection creation/index code, and report/write paths in `nomik_api_service`.

## Primary source areas

- `nomik_models/lib/classes/common_global_fields.dart`: fixed collection names and `DocType` values.
- `nomik_models/lib/models/**`: stored-map serializers, embedded models, runtime model fields, and domain enums.
- `nomik_api_service/lib/rest_api/sale/sale.dart`: source-collection selection in sales reporting.
- Purchase, sale, return, warehouse, accounting, scale, and product REST/service code: write behavior, void archive movement, dynamic collection naming, and calculated fields.
- Good cost services: `goodPriceHistory` and `goodCostRebuildJob` service-owned schemas.

## Evidence rules used

- A field is marked stored only when a current serializer/write path or explicit raw-document write supports it.
- Model members added only for grid/API output are listed as runtime, not stored.
- Separate physical collections that share one Dart model are each documented independently.
- Embedded models are documented inside the owning collection and are not promoted to imaginary collections.
- Meanings not established by model names, inline comments, or service behavior are described conservatively; no additional business code/value mapping is invented.

## Scope boundary

The fixed-collection audit is mechanically checked against the current `MCN` enum. `dbName` is excluded because it selects a database rather than naming a collection. `ware_docs_<warehouseId>` is included separately because it is created dynamically. Registry/licensing and purely local/UI models are listed in `non_collection_models.md` but are outside the main business reporting schema.
