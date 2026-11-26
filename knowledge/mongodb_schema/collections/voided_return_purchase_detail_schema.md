# `voidedReturnPurchaseDetail` collection

**Purpose:** Archived voided purchase-return line items.

**Primary model/source:** `ReturnPurchaseDetailModel` in `nomik_models/lib/models/purchase/return_purchase_detail_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `headerID` | ObjectId | nullable in model; expected | voidedReturnPurchaseHeader._id | Owning archived header in `voidedReturnPurchaseHeader`. |
| `goodGroupID` | ObjectId | always | goodGroup._id | Goods group reference. |
| `goodID` | ObjectId | nullable in model; expected | good._id | Returned product. |
| `unitPrice` | Number | always | - | Return unit price. |
| `count` | Number | always | - | Returned quantity. |
| `totalPrice` | Number | always | - | Return line total. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `goodGroupName` | String | runtime | goodGroup.groupName | Resolved group name. |
| `goodCode` | String | runtime | good.atb\|1001 | Resolved product code. |
| `goodName` | String | runtime | good.goodName | Resolved product name. |

## Important reporting rules

- Join `headerID -> voidedReturnPurchaseHeader._id`, never to the active header for a voided report.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
