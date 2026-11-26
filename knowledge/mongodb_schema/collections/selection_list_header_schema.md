# `selectionListHeader` collection

**Purpose:** Reusable product selection-list headers.

**Primary model/source:** `SelectionListHeaderModel` in `nomik_models/lib/models/group_good/selection_list_header_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `title` | String | always | - | List title. |
| `userID` | ObjectId | always | userGroup.users.id | User who created the list. |
| `regDate` | Date | always | - | UTC creation time. |
| `finalizedCount` | Number | always/current | - | Number of times the list was finalized/used. |
| `lastFinalizedDate` | Date | nullable | - | UTC last finalization time. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `username` | String | runtime | userGroup.users.id | User name produced by looking up `userID` in the embedded users array. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
