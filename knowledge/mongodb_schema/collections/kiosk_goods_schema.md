# `kioskGoods` collection

**Purpose:** Kiosk-specific quick product-selection groups.

**Primary model/source:** `QuickGoodsSelectionModel` in `nomik_models/lib/models/sale/quick_goods_selection_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `groupName` | String | always | - | Quick-selection group name. |
| `goodIDs` | Array<ObjectId> | always | good._id | Ordered/set-like product ids shown in the group. |

## Important reporting rules

- Same document schema as `quickGoodsSelection`, but a separate physical collection.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
