# `userGroup` collection

**Purpose:** User groups, embedded users, and permissions. There is no separate user collection.

**Primary model/source:** `UserGroupModel + embedded UserModel/PermissionModel` in `nomik_models/lib/models/user_group/user_group_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `name` | String | always | - | User-group name. |
| `permissions` | Array<Object> | optional | embedded | Group permission objects. |
| `users` | Array<Object> | optional | embedded | Users belonging to this group. |

## Embedded structure: `users[] / UserModel`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `id` | ObjectId | always | embedded user id | User identifier used by all `userID` references; note it is `id`, not `_id`. |
| `fullName` | String | always | - | User full/display name. |
| `userName` | String | always | - | Login/user name; new values are stored lowercase. |
| `userPass` | String | always | - | Password hash/encrypted credential; never expose it in reports. |
| `state` | Int32 | always | state convention | 0 active, 1 inactive. |
| `regDate` | Date | always | - | UTC user registration time. |

## Embedded structure: `permissions[] / PermissionModel`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `section` | String | always | PermissionsSection.name | Application permission section. |
| `fullAccess` | Boolean | always | - | Full access flag. |
| `save` | Boolean | always | - | Save/create permission. |
| `finalize` | Boolean | always | - | Finalize permission. |
| `edit` | Boolean | always | - | Edit permission. |
| `delete` | Boolean | always | - | Delete permission. |
| `report` | Boolean | always | - | Report permission. |

## Important reporting rules

- Every lookup from `userID`, `finalizedUserID`, or `voidedUserID` must match `userGroup.users.id` after unwinding/filtering the embedded array.
- Never project `users.userPass` into a report.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
