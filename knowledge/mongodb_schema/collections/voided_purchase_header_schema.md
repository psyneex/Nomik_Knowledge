# `voidedPurchaseHeader` collection

**Purpose:** Archived voided purchase headers.

**Primary model/source:** `PurchaseHeaderModel` in `nomik_models/lib/models/purchase/purchase_header_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `checkID` | ObjectId | always | - | Idempotency token; not a cheque relation. |
| `docNumber` | Int32/Int64 | always | - | Business purchase document number. |
| `invoiceNumber` | Int32/Int64 | always | - | Supplier invoice number recorded by Nomik. |
| `supplierID` | ObjectId | always | partner._id | Supplier partner. |
| `totalPrice` | Number | always | - | Gross line total. |
| `totalDiscount` | Number | always | - | Sum of item discounts. |
| `discountOnInvoice` | Number | always | - | Whole-invoice discount. |
| `totalTax` | Number | always | - | Total tax. |
| `payable` | Number | always | - | Final payable amount. |
| `warehouseID` | ObjectId | always | warehouse._id | Destination warehouse. |
| `description` | String | nullable | - | Free-text description. |
| `userID` | ObjectId | always | userGroup.users.id | Registering user. |
| `finalizedUserID` | ObjectId | nullable | userGroup.users.id | Finalizing user. |
| `voidedUserID` | ObjectId | voided collection | userGroup.users.id | Voiding user; report from `voidedPurchaseHeader`. |
| `finalized` | Boolean | always | - | Finalized state. |
| `applyDiscountPerItem` | Boolean | always | - | Whether invoice discount was allocated across line items. |
| `regDate` | Date | always | - | UTC creation time for active-document reports. |
| `finalizedDate` | Date | nullable | - | UTC finalization time. |
| `voidedDate` | Date | voided collection | - | UTC void time for voided-document reports. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `totalQuantity` | Number | runtime | purchaseDetail | Sum of purchase line quantities. |
| `supplierName` | String | runtime | partner.fullName | Supplier name. |
| `warehouseName` | String | runtime | warehouse.warehouseName | Destination warehouse name. |
| `username` | String | runtime | userGroup.users.id | User name produced by looking up `userID` in the embedded users array. |
| `finalizedUserName` | String | runtime | userGroup.users.id | Name produced from `finalizedUserID`; never filter as though it were stored. |
| `voidedUserName` | String | runtime | userGroup.users.id | Name produced from `voidedUserID` for archived voided documents. |

## Important reporting rules

- This is not a boolean view of `purchaseHeader`. The row was physically moved here.
- Use `voidedDate` and `voidedUserID` for void-event filters; use `regDate`/`userID` only for original creation context.
- Archived details are in `voidedPurchaseDetail`.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
