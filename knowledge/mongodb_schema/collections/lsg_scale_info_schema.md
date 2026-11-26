# `lsgScaleInfo` collection

**Purpose:** LSG scale network and pricing configuration.

**Primary model/source:** `ScaleConnectionInfoModel` in `nomik_models/lib/models/scale/scale_connection_info_model.dart`.

**Reporting role:** Configuration or operational collection; normally not a business reporting fact source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `ip` | String | always | - | Scale network IP address. |
| `port` | Int32 | always | - | Scale TCP port. |
| `scaleID` | Int32 | always | lsgScaleGoods.scaleID | Application/device numeric scale id. |
| `scaleName` | String | always | - | Scale display name. |
| `priceAtbId` | String | always | goodGroup.atb[].id | Exact product price attribute sent to the scale. |
| `unitType` | Int32 | always | scale unit convention | 1 use each product's unit; 2 force weight; 3 force quantity. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
