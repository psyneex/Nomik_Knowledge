# `checkHistory` collection

**Purpose:** Lifecycle operation history for received/issued checks.

**Primary model/source:** `GetPayCheckHistoryModel` in `nomik_models/lib/models/accounting/get_pay_check_history_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `checkID` | ObjectId | always | getCheck._id or payCheck._id | Check document id; operation/context determines which collection. |
| `operation` | Int32/Int64 | always | GetPayCheckOperation.value | Lifecycle operation value. |
| `description` | String | nullable | - | Operation note. |
| `assignedTo` | ObjectId | nullable | partner._id | Partner assigned in this operation. |
| `userID` | ObjectId | always | userGroup.users.id | User performing the operation. |
| `regDate` | Date | always | - | UTC operation time. |
| `assignedToName` | String | optional/denormalized | partner.fullName | Name snapshot that the model serializes when supplied. |
| `username` | String | optional/denormalized | userGroup.users.userName | User-name snapshot that the model serializes when supplied. |

## Important reporting rules

- `checkID` here is a real check reference. This differs from the idempotency `checkID` on sale/purchase headers.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
