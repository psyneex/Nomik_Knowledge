# `stockOutTransferHeader` collection

**Purpose:** Outbound stock-transfer headers.

**Primary model/source:** `StockTransferHeaderModel` in `nomik_models/lib/models/warehouse/stock_transfer_header_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `title` | String | always | - | Document title. |
| `docNumber` | Number | always | - | Business transfer document number. |
| `partnerID` | ObjectId | always | partner._id | Counterparty partner. |
| `warehouseID` | ObjectId | always | warehouse._id | Source for stock-out or destination for stock-in. |
| `defaultPriceID` | String | nullable | good dynamic field id | Product attribute id used as the default transfer price. |
| `regDate` | Date | always | - | UTC registration time. |
| `finalized` | Boolean | always | - | Finalized state. |
| `userID` | ObjectId | always | userGroup.users.id | Registering user. |
| `finalizedUserID` | ObjectId | nullable | userGroup.users.id | Finalizing user. |
| `finalizedDate` | Date | nullable | - | UTC finalization time. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `partnerName` | String | runtime | partner.fullName | Resolved partner name. |
| `warehouseName` | String | runtime | warehouse.warehouseName | Resolved warehouse name. |
| `defaultPriceName` | String | runtime | goodGroup.atb.name | Human-readable name of `defaultPriceID`. |
| `username` | String | runtime | userGroup.users.id | User name produced by looking up `userID` in the embedded users array. |
| `finalizedUserName` | String | runtime | userGroup.users.id | Name produced from `finalizedUserID`; never filter as though it were stored. |

## Important reporting rules

- Details are in `stockOutTransferDetail`.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
