# `goodGroup` collection

**Purpose:** Hierarchical goods groups and their dynamic attribute definitions.

**Primary model/source:** `GoodGroupModel + embedded GoodGroupAttributeModel` in `nomik_models/lib/models/group_good/good_group_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `pgID` | ObjectId | nullable | goodGroup._id | Parent group id; null/root sentinel represents a top-level group. |
| `groupName` | String | always | - | Group name. |
| `atb` | Array<Object> | optional | embedded | Attribute definitions inherited/used by goods in the group. |
| `state` | Int32 | always | state convention | 0 active, 1 inactive. |

## Embedded structure: `atb[] / GoodGroupAttributeModel`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `id` | String | always | good dynamic field name | Exact key stored on matching `good` documents; do not add or remove prefixes. |
| `name` | String | always | - | Human-readable attribute name. |
| `dataType` | String | always | AttributeDataType.name | Expected BSON/logical value type. |
| `allowShowToUser` | Boolean | always | - | Visibility flag. |
| `allowEditValue` | Boolean | always | - | Whether users may edit values. |
| `allowDeleteAtb` | Boolean | always | - | Whether the attribute definition can be deleted. |
| `sysAtb` | Boolean | always | - | System-defined attribute flag. |
| `force` | Boolean | always | - | Required-value flag. |
| `uniqueInGroup` | Boolean | always | - | Uniqueness within the goods group. |
| `uniqueInDB` | Boolean | always | - | Uniqueness across the database. |
| `isCode` | Boolean | always | - | Marks a code attribute. |
| `isPrice` | Boolean | always | - | Marks a price attribute. |
| `multiValue` | Boolean | always | - | Allows multiple/list values. |
| `ref` | Array<String> | nullable | - | Allowed/reference values for list-like attributes. |
| `value` | dynamic | optional | - | Optional value serialized with the attribute object; normally product values belong on `good` under this attribute's `id`. |

## Important reporting rules

- A product attribute field must be discovered from the applicable group's `atb[].id`; never invent a dynamic key.
- Inherited attributes may come from ancestor groups, so resolve the group hierarchy when necessary.
- `groupId` and `isInherited` are client/runtime context and are not stored inside `atb[]`; `defaultValue` is declared but not serialized by the current model.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
