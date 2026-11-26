# `userLoginLog` collection

**Purpose:** User login/logout sessions per POS.

**Primary model/source:** `UserLoginLogModel` in `nomik_models/lib/models/user_group/user_login_log_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `userID` | ObjectId | always | userGroup.users.id | Logged-in user. |
| `posID` | ObjectId | always | cash._id | POS/cash register. |
| `loginDate` | Date | always | - | UTC login time. |
| `logoutDate` | Date | nullable | - | UTC logout time; null means the session has no recorded logout. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `userName` | String | runtime | userGroup.users.userName | Resolved user name. |
| `cashName` | String | runtime | cash.cashName | Resolved POS name. |
| `timePeriod` | String | runtime | - | Formatted duration between login and logout/report time. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
