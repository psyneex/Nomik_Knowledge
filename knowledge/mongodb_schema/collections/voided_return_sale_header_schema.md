# `voidedReturnSaleHeader` collection

**Purpose:** Archived voided sales-return headers.

**Primary model/source:** `ReturnSaleHeaderModel` in `nomik_models/lib/models/sale/return_sale_header_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `checkID` | ObjectId | always | - | Idempotency token; not a cheque relation. |
| `docNumber` | Int32/Int64 | always | - | Sales-return document number. |
| `customerID` | ObjectId | always | partner._id | Customer returning goods. |
| `totalPrice` | Number | always | - | Total returned value. |
| `payByCash` | Number | always | - | Amount refunded in cash. |
| `payByBank` | Number | always | - | Amount refunded through a bank/card channel. |
| `payByBankId` | ObjectId | nullable | bank._id | Bank used for `payByBank`. |
| `returnToCredit` | Number | always | - | Amount restored to customer credit. |
| `warehouseID` | ObjectId | always | warehouse._id | Warehouse receiving returned goods. |
| `description` | String | nullable | - | Free-text description. |
| `userID` | ObjectId | always | userGroup.users.id | Registering user. |
| `finalizedUserID` | ObjectId | nullable | userGroup.users.id | Finalizing user. |
| `voidedUserID` | ObjectId | voided collection | userGroup.users.id | Voiding user. |
| `posId` | ObjectId | always | cash._id | POS/cash register. |
| `finalized` | Boolean | always | - | Finalized state. |
| `regDate` | Date | always | - | UTC creation time. |
| `finalizedDate` | Date | nullable | - | UTC finalization time. |
| `voidedDate` | Date | voided collection | - | UTC void time. |
| `saleHeaderID` | ObjectId | nullable | saleHeader._id or voidedSaleHeader._id | Original sale when the return was created from a sale. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `totalQuantity` | Number | runtime | returnSaleDetail | Sum of returned quantities. |
| `customerName` | String | runtime | partner.fullName | Customer name. |
| `posName` | String | runtime | cash.cashName | POS name. |
| `warehouseName` | String | runtime | warehouse.warehouseName | Warehouse name. |
| `saleHeaderDocNumber` | Number | runtime | saleHeader.docNumber | Original sale document number; lookup active and, when needed, voided sale headers. |
| `username` | String | runtime | userGroup.users.id | User name produced by looking up `userID` in the embedded users array. |
| `finalizedUserName` | String | runtime | userGroup.users.id | Name produced from `finalizedUserID`; never filter as though it were stored. |
| `voidedUserName` | String | runtime | userGroup.users.id | Name produced from `voidedUserID` for archived voided documents. |

## Important reporting rules

- This is not a boolean view of `returnSaleHeader`. The row was physically moved here.
- Use `voidedDate` and `voidedUserID` for void-event filters; use `regDate`/`userID` only for original creation context.
- Archived details are in `voidedReturnSaleDetail`.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
