# `bank` collection

**Purpose:** Bank account definitions and cached balance.

**Primary model/source:** `BankModel` in `nomik_models/lib/models/bank/bank_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `bankName` | String | always | - | Bank name. |
| `branchName` | String | always | - | Branch name. |
| `branchCode` | String | nullable | - | Branch code. |
| `accountHolder` | String | always | - | Account holder name. |
| `cardNumber` | String | nullable | - | Card number. |
| `accountNumber` | String | nullable | - | Account number. |
| `shebaNumber` | String | nullable | - | IBAN/Sheba number. |
| `address` | String | nullable | - | Branch/account address. |
| `accountBalance` | Number | stored | subsidiaryLedgerBank | Cached bank balance; ledger is authoritative for movements. |
| `connectToPos` | Boolean | always | - | Whether this bank account is connected to POS payments. |
| `state` | Int32 | always | state convention | 0 active, 1 inactive. |
| `regDate` | Date | always | - | UTC registration time. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `beginningAccount` | Number | input-only | subsidiaryLedgerBank | Opening amount used to create a beginning-balance ledger row; not kept on the bank document. |
| `rowInGrid` | Int32 | UI-only | - | UI row index. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
