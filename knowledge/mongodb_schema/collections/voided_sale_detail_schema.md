# `voidedSaleDetail` collection

**Purpose:** Archived voided sale line items.

**Primary model/source:** `SaleDetailModel` in `nomik_models/lib/models/sale/sale_detail_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `headerID` | ObjectId | nullable in model; expected | voidedSaleHeader._id | Owning archived header in `voidedSaleHeader`. |
| `goodGroupID` | ObjectId | always | goodGroup._id | Goods group snapshot/reference for the line. |
| `goodID` | ObjectId | nullable in model; expected | good._id | Sold product. |
| `unitPrice` | Number | always | - | Unit sale price before line discount/tax calculations. |
| `count` | Number | always | - | Sold quantity. |
| `discount` | Number | always | - | Line discount amount. |
| `tax` | Number | always | - | Line tax amount. |
| `totalPrice` | Number | always | - | Final line total. |
| `returnedCount` | Number | optional | returnSaleDetail | Total quantity linked to return lines, including non-finalized returns. |
| `finalizedReturnedCount` | Number | current schema | returnSaleDetail | Quantity already returned by finalized return-sale documents. |
| `profit` | Number | current schema | - | Current profit for the line after finalized return effects. |
| `isFinalProfit` | Boolean | current schema | - | Whether profit/cost resolution is final rather than provisional. |
| `costPrice` | Number | current schema | - | Cost basis used for the line profit calculation. |
| `profitUnitPrice` | Number | current schema | - | Net per-unit sale amount used in profit calculation. |
| `profitSourceDocID` | ObjectId | nullable | purchase/stock source | Source inventory document chosen for profit/cost resolution. |
| `inventoryEffectDate` | Date | nullable | ware_docs_<warehouseId>.regDate | Effective inventory timestamp used by cost/profit rebuilding. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `goodGroupName` | String | runtime | goodGroup.groupName | Resolved group name. |
| `goodCode` | String | runtime | good.atb\|1001 | Resolved product code. |
| `goodName` | String | runtime | good.goodName | Resolved product name. |
| `kioskGroupId` | String | runtime | kioskGoods._id | Kiosk quick-group id added for kiosk presentation. |
| `kioskGroupName` | String | runtime | kioskGoods.groupName | Kiosk quick-group name added for kiosk presentation. |

## Important reporting rules

- Join `headerID -> voidedSaleHeader._id`, never to the active header for a voided report.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
