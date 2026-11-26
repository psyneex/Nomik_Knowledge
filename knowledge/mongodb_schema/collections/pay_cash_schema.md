# `payCash` collection

**Purpose:** Money document collection for `payCash`.

**Primary model/source:** `GetPayMoneyModel` in `nomik_models/lib/models/accounting/get_pay_money_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `docNumber` | Int32/Int64 | always | - | Business document number. |
| `partnerID` | ObjectId | nullable | partner._id | Counterparty partner. |
| `posID` | ObjectId | nullable | cash._id | Cash/POS account used by cash documents. |
| `bankID` | ObjectId | nullable | bank._id | Bank account used by bank documents. |
| `amount` | Number | always | - | Receipt/payment amount. |
| `docDate` | Date | always | - | Business date selected for the transaction. |
| `type` | String | always | GetPayMoneyType.name | One of `getCash`, `getBank`, `payCash`, `payBank`; physical collection must agree with it. |
| `description` | String | nullable | - | Free-text description. |
| `userID` | ObjectId | always | userGroup.users.id | Registering user. |
| `regDate` | Date | always | - | UTC registration time. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `partnerName` | String | runtime | partner.fullName | Resolved partner name. |
| `posName` | String | runtime | cash.cashName | Resolved cash/POS name. |
| `bankName` | String | runtime | bank.bankName | Resolved bank name. |
| `username` | String | runtime | userGroup.users.id | User name produced by looking up `userID` in the embedded users array. |

## Important reporting rules

- Although the model is shared, `payCash` is a separate physical collection. Validate that `type == 'payCash'` when data quality matters.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
