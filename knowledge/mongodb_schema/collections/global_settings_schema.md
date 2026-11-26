# `globalSettings` collection

**Purpose:** Single-document global financial settings.

**Primary model/source:** `GlobalSettingsModel` in `nomik_models/lib/models/global/global_settings_model.dart`.

**Reporting role:** Configuration or operational collection; normally not a business reporting fact source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `priceType` | Int32 | always | currency convention | 1 Rial, 2 Toman, 3 Dollar, 4 Euro. |
| `tax` | Double/Number | always | - | Default tax rate/value used by the application. |

## Important reporting rules

- `defaultSalePrice` remains in a Dart fields enum but is not serialized by the current model; do not query it.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
