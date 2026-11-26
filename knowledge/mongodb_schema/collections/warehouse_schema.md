# `warehouse` collection

**Purpose:** Warehouse definitions; every warehouse also owns a dynamic movement collection.

**Primary model/source:** `WarehouseModel` in `nomik_models/lib/models/warehouse/warehouse_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `warehouseName` | String | always | - | Warehouse name. |
| `state` | Int32 | always | state convention | 0 active, 1 inactive. |
| `regDate` | Date | always | - | UTC registration time. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `rowInGrid` | Int32 | UI-only | - | UI row index, not stored. |

## Important reporting rules

- For `_id = X`, movement history is in `ware_docs_X` and current stock on each product is `good['ware|X']`.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
