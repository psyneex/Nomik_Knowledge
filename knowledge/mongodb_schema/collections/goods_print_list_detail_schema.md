# `goodsPrintListDetail` collection

**Purpose:** Product rows and quantities in print lists.

**Primary model/source:** `GoodsPrintListDetailModel` in `nomik_models/lib/models/group_good/goods_print_list_detail_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `headerID` | ObjectId | always | goodsPrintListHeader._id | Owning print list. |
| `goodID` | ObjectId | always | good._id | Product to print. |
| `tagQty` | Number | always | - | Tag quantity. |
| `lableQty` | Number | always | - | Label quantity; field spelling is intentionally `lableQty` in storage. |
| `<priceAttributeId>` | Number | optional dynamic fields | goodGroup.atb[].id | Captured/print price keyed by the exact selected price attribute id. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `goodName` | String | runtime/canonical lookup | good.goodName | Product name; even if a client-supplied snapshot exists, resolve from `good` for canonical reporting. |
| `goodCode` | String | runtime/canonical lookup | good.atb\|1001 | Product code; resolve from `good` for canonical reporting. |
| `price1Id` | String | model-only selector | good dynamic field id | Its value becomes the first actual MongoDB price key; this literal name is not the intended stored key. |
| `price2Id` | String | model-only selector | good dynamic field id | Its value becomes the second actual MongoDB price key. |
| `price3Id` | String | model-only selector | good dynamic field id | Its value becomes the third actual MongoDB price key. |
| `price4Id` | String | model-only selector | good dynamic field id | Its value becomes the fourth actual MongoDB price key. |
| `price1` | Number | model-only slot | dynamic price key | Runtime value loaded from the key selected by `price1Id`. |
| `price2` | Number | model-only slot | dynamic price key | Runtime value loaded from the key selected by `price2Id`. |
| `price3` | Number | model-only slot | dynamic price key | Runtime value loaded from the key selected by `price3Id`. |
| `price4` | Number | model-only slot | dynamic price key | Runtime value loaded from the key selected by `price4Id`. |

## Important reporting rules

- The save endpoint inserts the supplied detail map after ObjectId conversion without a closed-field whitelist. Extra denormalized client fields may exist and must not be treated as canonical business dimensions.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
