# `kioskSettings` collection

**Purpose:** Single-document kiosk display/hall settings.

**Primary model/source:** `KioskSettingsModel` in `nomik_models/lib/models/kiosk/kiosk_settings_model.dart`.

**Reporting role:** Configuration or operational collection; normally not a business reporting fact source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `lineCount` | Int32 | always | - | Number of display lines. |
| `atbSettings` | Array<Object> | always | embedded | Displayed product-attribute settings. |
| `kioskHalls` | Array<Object> | nullable | embedded | Configured halls/takeaway modes. |

## Embedded structure: `atbSettings[] / KioskAtbSettings`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `atbId` | String | always | good dynamic field id | Product attribute displayed in kiosk. |
| `showTitle` | Boolean | always | - | Whether to show the attribute title. |
| `fontSize` | Double | always | - | Kiosk display font size. |

## Embedded structure: `kioskHalls[] / KioskHalls`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `id` | ObjectId | always | saleHeader.kioskHallId | Hall identifier. |
| `displayName` | String | always | - | Hall display name. |

## Important reporting rules

- `kioskGroupPrints` is declared in an enum but not serialized into this MongoDB collection; it is local kiosk state.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
