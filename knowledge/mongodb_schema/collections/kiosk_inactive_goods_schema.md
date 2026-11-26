# `kioskInactiveGoods` collection

**Purpose:** Single kiosk exclusion list.

**Primary model/source:** `raw singleton` in `nomik_api_service/lib/rest_api/good_group/quick_goods_selection.dart`.

**Reporting role:** Configuration or operational collection; normally not a business reporting fact source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `goodIDs` | Array<ObjectId> | always | good._id | Products disabled in the kiosk. |

## Important reporting rules

- The API deletes all rows then inserts one document; treat this as a singleton collection.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
