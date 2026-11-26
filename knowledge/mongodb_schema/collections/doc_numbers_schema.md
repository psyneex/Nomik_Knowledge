# `docNumbers` collection

**Purpose:** Atomic counters for business document/invoice numbers.

**Primary model/source:** `raw counter document` in `nomik_api_service/lib/rest_api/global/manage_doc_numbers.dart`.

**Reporting role:** Configuration or operational collection; normally not a business reporting fact source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `collName` | String | always | logical counter key | Counter name such as a document collection key or `saleInvoiceNumber`. |
| `lastNumber` | Int32/Int64 | always | - | Last allocated number. |
| `lastReset` | Date | saleInvoiceNumber only | - | UTC last periodic reset time for the sale invoice counter. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
