# `goodPriceHistory` collection

**Purpose:** Time-ordered product cost/price state effects used to rebuild product cost fields.

**Primary model/source:** `GoodPriceHistoryFields (service-owned)` in `nomik_api_service/lib/service/good_price_history_service.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `goodID` | ObjectId | always | good._id | Affected product. |
| `sourceType` | Int32/Int64 | always | DocType.value plus -1/-2 | Source operation: normal `DocType.value`, -1 baseline, or -2 externally observed state. |
| `sourceDocID` | ObjectId | always | source selected by sourceType | Source document id; baseline rows use `goodID`. |
| `effectiveDate` | Date | always | - | UTC ordering time for applying the effect. |
| `voided` | Boolean | always | - | Whether this effect is excluded from rebuild calculations; this is distinct from document archive collections. |
| `values` | Object | always | good dynamic cost fields | Changed tracked values keyed by exact product field id; current service excludes keys beginning `atb\|`. |
| `quantityBefore` | Number | optional | - | Inventory quantity immediately before the cost event. |
| `averageBefore` | Number | optional | - | Average cost immediately before the event. |
| `buyQuantity` | Number | optional | - | Purchased quantity contributing to weighted cost. |
| `buyValue` | Number | optional | - | Purchased value contributing to weighted cost. |

## Important reporting rules

- Sort effects by `effectiveDate`, then `_id`; only `voided:false` participates in rebuilds.
- Rows older than the retention window may be compacted into the -1 baseline, so this is not an unlimited immutable audit log.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
