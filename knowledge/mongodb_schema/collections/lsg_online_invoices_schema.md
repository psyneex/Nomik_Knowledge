# `lsgOnlineInvoices` collection

**Purpose:** Short-lived scale transaction/barcode readings.

**Primary model/source:** `LSGInvoiceModel` in `nomik_models/lib/models/scale/lsg_invoice_model.dart`.

**Reporting role:** Configuration or operational collection; normally not a business reporting fact source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `totalBarcode` | String | always | - | Raw full barcode received from the scale. |
| `quantity` | Number | always | - | Quantity/weight encoded by the scale. |
| `scaleID` | Int32 | always | lsgScaleInfo.scaleID | Numeric source scale id. |
| `plu` | Int32 | always | lsgScaleGoods.pluNo | PLU number from the scale. |
| `unitPrice` | Int32 | always | - | Unit price encoded by the scale. |
| `regDate` | Date | always | - | UTC receipt time. |

## Important reporting rules

- The service deletes rows older than 16 hours. This is an operational buffer, not historical sales evidence.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
