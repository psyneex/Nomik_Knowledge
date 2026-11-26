# `stockTakingDetail` collection

**Purpose:** Per-product stocktaking observations and adjustments.

**Primary model/source:** `StockTakingDetailModel` in `nomik_models/lib/models/warehouse/stock_taking_detail_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `headerID` | ObjectId | always | stockTakingHeader._id | Owning stocktake. |
| `goodGroupID` | ObjectId | always | goodGroup._id | Goods group. |
| `goodID` | ObjectId | always | good._id | Counted product. |
| `quantityBefore` | Number | always | - | System quantity before count. |
| `valueBeforeStocktake` | Number | always | - | Inventory value before count. |
| `countedQuantity` | Number | always | - | Physical counted quantity. |
| `valueAfterStocktake` | Number | always | - | Inventory value after count. |
| `difference` | Number | always | - | `countedQuantity - quantityBefore`. |
| `incomingPrice` | Number | always | - | Valuation used for positive adjustments. |
| `outgoingPrice` | Number | always | - | Valuation used for negative adjustments. |
| `userID` | ObjectId | always | userGroup.users.id | User entering the count. |
| `regDate` | Date | always | - | UTC entry/update time. |
| `posID` | ObjectId | always | cash._id | POS/client entering the count. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `goodGroupName` | String | runtime | goodGroup.groupName | Group name. |
| `goodName` | String | runtime | good.goodName | Product name. |
| `goodCode` | String | runtime | good.atb\|1001 | Product code. |
| `goodUnit` | String | runtime | good.atb\|1003 | Main unit. |
| `userName` | String | runtime | userGroup.users.userName | Entry user name. |
| `posName` | String | runtime | cash.cashName | Entry POS name. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
