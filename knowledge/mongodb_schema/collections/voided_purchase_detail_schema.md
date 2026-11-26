# `voidedPurchaseDetail` collection

**Purpose:** Archived voided purchase line items.

**Primary model/source:** `PurchaseDetailModel` in `nomik_models/lib/models/purchase/purchase_detail_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `rowIndex` | Int32/Int64 | always | - | Stable line order within the purchase document. |
| `headerID` | ObjectId | nullable in model; expected | voidedPurchaseHeader._id | Owning archived header in `voidedPurchaseHeader`. |
| `goodGroupID` | ObjectId | always | goodGroup._id | Goods group reference. |
| `goodID` | ObjectId | nullable in model; expected | good._id | Purchased product. |
| `unitPrice` | Number | nullable | - | Purchase unit price before allocated discounts/tax. |
| `count` | Number | always | - | Purchased quantity. |
| `itemDiscount` | Number | current schema | - | Discount entered specifically for this line. |
| `invoiceDiscount` | Number | current schema | - | Share of document-level discount allocated to this line. |
| `tax` | Number | always | - | Line tax amount. |
| `totalPrice` | Number | always | - | Final line total after discounts/tax. |
| `salePrices` | Object | always/current | good dynamic attributes | Snapshot/map of sale-price attribute ids to values at purchase time. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `goodGroupName` | String | runtime | goodGroup.groupName | Resolved group name. |
| `goodCode` | String | runtime | good.atb\|1001 | Resolved product code. |
| `goodName` | String | runtime | good.goodName | Resolved product name. |
| `lastSupplierName` | String | runtime | partner.fullName | Resolved last supplier of the product. |
| `row` | Int32 | UI-only | - | Grid row number (`rowInGrid` in the Dart class), not a stored purchase-line field. |

## Important reporting rules

- Join `headerID -> voidedPurchaseHeader._id`, never to the active header for a voided report.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
