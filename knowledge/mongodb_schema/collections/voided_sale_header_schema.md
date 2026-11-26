# `voidedSaleHeader` collection

**Purpose:** Archived voided sale headers.

**Primary model/source:** `SaleHeaderModel` in `nomik_models/lib/models/sale/sale_header_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `checkID` | ObjectId | always | - | Idempotency token used to prevent duplicate saves; it is not a check/cheque relation. |
| `docNumber` | Int32/Int64 | always | - | Business document number. |
| `invoiceNumber` | Int32/Int64 | always | - | Sale invoice sequence number. |
| `customerID` | ObjectId | always | partner._id | Customer; customers and suppliers share the `partner` collection. |
| `totalPrice` | Number | always | - | Gross line total before document-level adjustments. |
| `totalDiscount` | Number | always | - | Sum of line-level discounts. |
| `discountOnInvoice` | Number | always | - | Discount applied to the invoice as a whole. |
| `totalTax` | Number | always | - | Total tax amount. |
| `payable` | Number | always | - | Final amount payable after discounts and tax. |
| `totalProfit` | Number | current schema | saleDetail.profit | Stored/cached total profit; detail-level `profit` remains the authoritative breakdown. |
| `getByCash` | Number | always | - | Amount received in cash. |
| `getByBank1` | Number | always | - | Amount received through the first bank/card channel. |
| `getByBankId1` | ObjectId | nullable | bank._id | Bank account for `getByBank1`. |
| `getByBank2` | Number | always | - | Amount received through the second bank/card channel. |
| `getByBankId2` | ObjectId | nullable | bank._id | Bank account for `getByBank2`. |
| `getByCredit` | Number | always | - | Amount posted to customer credit instead of immediate payment. |
| `taraReferenceNumber` | String | nullable | - | Optional Tara/payment-provider reference number. |
| `warehouseID` | ObjectId | always | warehouse._id | Warehouse affected by the sale. |
| `description` | String | nullable | - | Free-text document description. |
| `userID` | ObjectId | always | userGroup.users.id | User who registered the document. |
| `finalizedUserID` | ObjectId | nullable | userGroup.users.id | User who finalized the document; null/absent for drafts or legacy rows. |
| `voidedUserID` | ObjectId | voided collection | userGroup.users.id | User who voided the document; use only in `voidedSaleHeader`. |
| `posId` | ObjectId | always | cash._id | POS/cash register that created the sale. |
| `finalized` | Boolean | always | - | `true` for finalized documents and `false` for drafts. |
| `regDate` | Date | always | - | UTC registration/creation time; use for active-document date reports. |
| `finalizedDate` | Date | nullable | - | UTC finalization time. |
| `voidedDate` | Date | voided collection | - | UTC void time; use for date filters when reporting voided documents. |
| `kioskHallId` | ObjectId | nullable | kioskSettings.kioskHalls.id | Kiosk hall/takeaway identifier for kiosk-originated sales. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `totalQuantity` | Number | runtime | saleDetail | Sum of line quantities, created by aggregation. |
| `customerName` | String | runtime | partner.fullName | Customer name resolved from `customerID`. |
| `bankName1` | String | runtime | bank.bankName | First payment bank name resolved from `getByBankId1`. |
| `bankName2` | String | runtime | bank.bankName | Second payment bank name resolved from `getByBankId2`. |
| `posName` | String | runtime | cash.cashName | POS name resolved from `posId`. |
| `warehouseName` | String | runtime | warehouse.warehouseName | Warehouse name resolved from `warehouseID`. |
| `username` | String | runtime | userGroup.users.id | User name produced by looking up `userID` in the embedded users array. |
| `finalizedUserName` | String | runtime | userGroup.users.id | Name produced from `finalizedUserID`; never filter as though it were stored. |
| `voidedUserName` | String | runtime | userGroup.users.id | Name produced from `voidedUserID` for archived voided documents. |

## Important reporting rules

- This is not a boolean view of `saleHeader`. The row was physically moved here.
- Use `voidedDate` and `voidedUserID` for void-event filters; use `regDate`/`userID` only for original creation context.
- Archived details are in `voidedSaleDetail`.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
