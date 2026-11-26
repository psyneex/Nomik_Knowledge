# `returnPurchaseHeader` collection

**Purpose:** Active purchase-return headers.

**Primary model/source:** `ReturnPurchaseHeaderModel` in `nomik_models/lib/models/purchase/return_purchase_header_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `checkID` | ObjectId | always | - | Idempotency token; not a cheque relation. |
| `docNumber` | Int32/Int64 | always | - | Return-purchase document number. |
| `supplierID` | ObjectId | always | partner._id | Supplier receiving returned goods. |
| `totalPrice` | Number | always | - | Total returned purchase value. |
| `warehouseID` | ObjectId | always | warehouse._id | Warehouse from which goods leave. |
| `description` | String | nullable | - | Free-text description. |
| `userID` | ObjectId | always | userGroup.users.id | Registering user. |
| `finalizedUserID` | ObjectId | nullable | userGroup.users.id | Finalizing user. |
| `finalized` | Boolean | always | - | Finalized state. |
| `regDate` | Date | always | - | UTC creation time. |
| `finalizedDate` | Date | nullable | - | UTC finalization time. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `totalQuantity` | Number | runtime | returnPurchaseDetail | Sum of returned quantities. |
| `supplierName` | String | runtime | partner.fullName | Supplier name. |
| `warehouseName` | String | runtime | warehouse.warehouseName | Warehouse name. |
| `username` | String | runtime | userGroup.users.id | User name produced by looking up `userID` in the embedded users array. |
| `finalizedUserName` | String | runtime | userGroup.users.id | Name produced from `finalizedUserID`; never filter as though it were stored. |

## Important reporting rules

- Active details are separate in `returnPurchaseDetail`.
- Voided documents are moved to `voidedReturnPurchaseHeader`/`voidedReturnPurchaseDetail`; active reports must not union them.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
