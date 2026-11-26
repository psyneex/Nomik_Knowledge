# `posHandover` collection

**Purpose:** POS handover/shift settlement records.

**Primary model/source:** `PosHandoverModel` in `nomik_models/lib/models/cash/pos_handover_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `posID` | ObjectId | always | cash._id | Handed-over POS. |
| `handoverDate` | Date | always | - | UTC handover time. |
| `receivingUserID` | ObjectId | always | userGroup.users.id | User receiving the POS. |
| `posBalanceAtHandover` | Number | always | - | POS balance at handover. |
| `transferredAmount` | Number | always | - | Amount transferred during handover. |
| `transferMoneyToBankID` | ObjectId | nullable | bank._id | Destination bank when transferred to a bank. |
| `transferMoneyToPosID` | ObjectId | nullable | cash._id | Destination POS when transferred to another POS. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `posName` | String | runtime | cash.cashName | Source POS name. |
| `receivingUserName` | String | runtime | userGroup.users.userName | Receiving user name. |
| `transferMoneyToBankName` | String | runtime | bank.bankName | Destination bank name. |
| `transferMoneyToPosName` | String | runtime | cash.cashName | Destination POS name. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
