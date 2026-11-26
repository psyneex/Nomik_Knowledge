# `stockTakingHeader` collection

**Purpose:** Stocktaking session headers.

**Primary model/source:** `StockTakingHeaderModel` in `nomik_models/lib/models/warehouse/stock_taking_header_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `title` | String | always | - | Stocktake title. |
| `docNumber` | Number | always | - | Business document number. |
| `openUserID` | ObjectId | always | userGroup.users.id | User who opened the stocktake. |
| `warehouseID` | ObjectId | always | warehouse._id | Counted warehouse. |
| `defaultPriceID` | String | always | good dynamic field id | Default valuation attribute id. |
| `startDate` | Date | always | - | UTC opening time. |
| `finalized` | Boolean | always | - | Finalized state. |
| `finalizedDate` | Date | nullable | - | UTC finalization time. |
| `finalizedUserID` | ObjectId | nullable | userGroup.users.id | Finalizing user. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `openUsername` | String | runtime | userGroup.users.userName | Opening user name. |
| `finalizedUserName` | String | runtime | userGroup.users.userName | Finalizing user name. |
| `warehouseName` | String | runtime | warehouse.warehouseName | Warehouse name. |
| `defaultPriceName` | String | runtime | goodGroup.atb.name | Valuation attribute name. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
