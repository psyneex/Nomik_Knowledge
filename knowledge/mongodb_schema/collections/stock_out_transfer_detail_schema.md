# `stockOutTransferDetail` collection

**Purpose:** Outbound stock-transfer product lines.

**Primary model/source:** `StockTransferDetailModel` in `nomik_models/lib/models/warehouse/stock_transfer_detail_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `headerID` | ObjectId | nullable in model; expected | matching stock transfer header | Owning stock transfer header. |
| `goodID` | ObjectId | always | good._id | Transferred product. |
| `count` | Number | always | - | Transferred quantity. |
| `price` | Number | always | - | Unit transfer valuation. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `goodName` | String | runtime | good.goodName | Resolved product name. |
| `goodCode` | String | runtime | good.atb\|1001 | Resolved product code. |
| `totalPrice` | Number | runtime | - | Computed as `count * price`. |

## Important reporting rules

- Join `headerID -> stockOutTransferHeader._id`.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
