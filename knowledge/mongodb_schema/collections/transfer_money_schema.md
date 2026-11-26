# `transferMoney` collection

**Purpose:** Transfers between cash/POS and bank accounts.

**Primary model/source:** `TransferMoneyModel` in `nomik_models/lib/models/accounting/transfer_money_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `docNumber` | Int32/Int64 | always | - | Business document number. |
| `fromPosID` | ObjectId | nullable | cash._id | Source POS when source is cash. |
| `fromBankID` | ObjectId | nullable | bank._id | Source bank when source is bank. |
| `toPosID` | ObjectId | nullable | cash._id | Destination POS when destination is cash. |
| `toBankID` | ObjectId | nullable | bank._id | Destination bank when destination is bank. |
| `amount` | Number | always | - | Transferred amount. |
| `docDate` | Date | always | - | Business transfer date. |
| `description` | String | nullable | - | Free-text description. |
| `userID` | ObjectId | always | userGroup.users.id | Registering user. |
| `regDate` | Date | always | - | UTC registration time. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `fromPosName` | String | runtime | cash.cashName | Source POS name. |
| `fromBankName` | String | runtime | bank.bankName | Source bank name. |
| `toPosName` | String | runtime | cash.cashName | Destination POS name. |
| `toBankName` | String | runtime | bank.bankName | Destination bank name. |
| `username` | String | runtime | userGroup.users.id | User name produced by looking up `userID` in the embedded users array. |

## Important reporting rules

- Exactly one source side and one destination side should normally be populated; do not sum nullable ids as separate transfers.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
