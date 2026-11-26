# `selectionListDetail` collection

**Purpose:** Product rows in selection lists.

**Primary model/source:** `SelectionListDetailModel` in `nomik_models/lib/models/group_good/selection_list_detail_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `headerID` | ObjectId | always | selectionListHeader._id | Owning list. |
| `goodID` | ObjectId | always | good._id | Selected product. |
| `<priceAttributeId>` | Number | zero to four dynamic fields | goodGroup.atb[].id | Captured price keyed by the exact selected product-price attribute id; literal `price1Id`/`price1` names are not the intended storage shape. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `goodName` | String | runtime | good.goodName | Resolved product name. |
| `goodCode` | String | runtime | good.atb\|1001 | Resolved product code. |
| `lastPurchasePrice` | Number | runtime | good.1008 | Resolved last purchase price. |
| `price1Id` | String | model-only selector | good dynamic field id | Its value becomes the first actual MongoDB price key; this literal name is not the intended stored key. |
| `price2Id` | String | model-only selector | good dynamic field id | Its value becomes the second actual MongoDB price key. |
| `price3Id` | String | model-only selector | good dynamic field id | Its value becomes the third actual MongoDB price key. |
| `price4Id` | String | model-only selector | good dynamic field id | Its value becomes the fourth actual MongoDB price key. |
| `price1` | Number | model-only slot | dynamic price key | Runtime value loaded from the key selected by `price1Id`. |
| `price2` | Number | model-only slot | dynamic price key | Runtime value loaded from the key selected by `price2Id`. |
| `price3` | Number | model-only slot | dynamic price key | Runtime value loaded from the key selected by `price3Id`. |
| `price4` | Number | model-only slot | dynamic price key | Runtime value loaded from the key selected by `price4Id`. |

## Important reporting rules

- The save endpoint inserts a cleaned client map rather than enforcing a closed BSON schema. Legacy/client-supplied extra keys can exist; use the documented ids and dynamic price definitions as canonical.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
