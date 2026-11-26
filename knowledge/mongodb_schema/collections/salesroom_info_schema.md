# `salesroomInfo` collection

**Purpose:** Single-document store/business identity and contact information.

**Primary model/source:** `SalesRoomInfoModel` in `nomik_models/lib/models/global/sales_room_info_model.dart`.

**Reporting role:** Configuration or operational collection; normally not a business reporting fact source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `name` | String | always | - | Encrypted at rest by the application; not directly human-readable in raw MongoDB. |
| `phone` | String | nullable | - | Landline phone. |
| `cellPhone` | String | nullable | - | Mobile phone. |
| `site` | String | nullable | - | Website. |
| `email` | String | nullable | - | Email address. |
| `identityCode` | String | nullable | - | Store/business identity code. |
| `instagram` | String | nullable | - | Instagram account. |
| `whatsApp` | String | nullable | - | WhatsApp contact. |
| `address` | String | nullable | - | Postal address. |
| `logo` | String | nullable | - | Logo payload/reference. |
| `infoBarCode` | String | nullable | - | Store information barcode payload. |
| `regDataID` | ObjectId | nullable | registry data | Related registry record id. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
