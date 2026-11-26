# `saleSettings` collection

**Purpose:** Single-document sales behavior settings.

**Primary model/source:** `SaleSettingsModel` in `nomik_models/lib/models/sale/sale_settings.dart`.

**Reporting role:** Configuration or operational collection; normally not a business reporting fact source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `startInvoiceNumber` | Int32 | always | - | Invoice number used when a reset period rolls over. |
| `invoiceNumberRestartPeriod` | String | always | - | `day`, `week`, `month`, `year`, or non-resetting fallback. |
| `autoFinalizeDocumentAfterSave` | Boolean | always | - | Auto-finalize sales after save. |
| `autoFinalizeReturnSaleDocumentAfterSave` | Boolean | always | - | Auto-finalize sales returns after save. |
| `passwordForRemoveItemFromInvoice` | String | nullable | - | Sensitive removal password; never expose in reports. |
| `showWarningWhenSalePriceBelowPurchasePrice` | Boolean | always | - | Warning behavior flag. |
| `basedOnLastPurchasePrice` | Boolean | always | good.1008 | Compare against last purchase price. |
| `basedOnLastPurchasePriceAfterDiscount` | Boolean | always | good.1019 | Compare against last purchase price after discount. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
