# `mainUnitSetting` collection

**Purpose:** Automatic product-code counters by main unit.

**Primary model/source:** `UnitSettingsFields (raw documents)` in `nomik_models/lib/models/group_good/good_group_model.dart`.

**Reporting role:** Configuration or operational collection; normally not a business reporting fact source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `unitName` | String | always | good.atb\|1003 | Main-unit name/key. |
| `startCode` | Int32/Int64 | optional | - | Configured starting code; absence/zero disables auto-code for the unit. |
| `lastCode` | Int32/Int64 | optional | - | Last allocated automatic code. |
| `convertUnit` | dynamic | declared but unused | - | Declared legacy field; current API does not read/write it, so do not rely on it. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
