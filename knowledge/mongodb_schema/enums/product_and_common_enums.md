# Product and common reporting enums/conventions

## `AttributeDataType`

**Source:** `nomik_models/lib/models/group_good/good_group_attribute_model.dart`.

Stored in `goodGroup.atb[].dataType` as the exact enum-name string.

| Stored string | Expected logical value on `good.<atb.id>` |
|---|---|
| `string` | String |
| `int` | Integer numeric value |
| `decimal` | Numeric decimal/floating value |
| `boolean` | Boolean |
| `date` | BSON Date |
| `list` | Value selected from/reference to `atb[].ref`; inspect actual attribute definition |
| `objectId` | ObjectId |

Never infer the type from the displayed attribute name.

## Master-record `state`

For master models documented with the common state convention:

| Value | Meaning |
|---:|---|
| 0 | Active |
| 1 | Inactive |

This convention is not the same as cheque `situation`, job `status`, document `finalized`, or archive/void state.

## `finalized`

`finalized` is a stored Boolean on transactional headers. `true` means finalized and `false` means draft/unfinalized. It does **not** mean active versus voided; voiding is represented by physical archive collections.

## Partner numeric conventions

| Field | Value | Meaning |
|---|---:|---|
| `partner.type` | 0 | Customer |
| `partner.type` | 1 | Supplier |
| `partner.type` | 2 | Both customer and supplier |
| `partner.naturalOrLegal` | 0 | Natural person |
| `partner.naturalOrLegal` | 1 | Legal entity |
| `partner.gender` | 0 | Man |
| `partner.gender` | 1 | Woman |

These mappings come from the current `PartnerModel` display/filter helpers. Other gender values currently produce no display meaning.

## Scale connection `unitType`

Stored as an integer on `lsgScaleInfo`:

| Value | Meaning |
|---:|---|
| 1 | Use each product's configured unit. |
| 2 | Force all units to weight. |
| 3 | Force all units to quantity/count. |
