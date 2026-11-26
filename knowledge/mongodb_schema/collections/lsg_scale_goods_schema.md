# `lsgScaleGoods` collection

**Purpose:** Mapping of products to per-scale PLU numbers.

**Primary model/source:** `ScaleGoodsModel` in `nomik_models/lib/models/scale/scale_goods_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `goodID` | ObjectId | always | good._id | Mapped product. |
| `scaleID` | Int32 | always | lsgScaleInfo.scaleID | Numeric target scale id; this is not an ObjectId. |
| `pluNo` | Int32 | always | lsgOnlineInvoices.plu | PLU number programmed on the scale. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
