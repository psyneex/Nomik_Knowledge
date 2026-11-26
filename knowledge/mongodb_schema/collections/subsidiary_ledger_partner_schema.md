# `subsidiaryLedgerPartner` collection

**Purpose:** Double-entry subsidiary ledger rows for partner operational account.

**Primary model/source:** `SubsidiaryLedgerModel` in `nomik_models/lib/models/accounting/subsidiary_ledger_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `debtor` | Number | only when > 0 | - | Debit amount; absent when the entry is purely credit. |
| `creditor` | Number | only when > 0 | - | Credit amount; absent when the entry is purely debit. |
| `docType` | Int32/Int64 | always | DocType.value | Operation/source type; resolve `docID` only together with this value. |
| `docID` | ObjectId | absent for beginningBalance | collection selected by docType | Source document header id; deliberately omitted for opening balances. |
| `docNumber` | Int32/Int64 | always | - | Human-facing source document number; zero is used for opening balances. |
| `subjectID` | ObjectId | always | partner._id | Subject of this partner operational account entry. |
| `regDate` | Date | always | - | UTC accounting entry time. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `collName` | String | application-only | MCN | Routing value in Dart; not stored in MongoDB. |
| `balance` | Number | runtime | - | Running/cumulative balance calculated by the report pipeline. |
| `subjectName` | String | runtime | partner/cash/bank | Resolved subject name. |
| `explanation` | String | runtime | DocType | Translated operation description derived from `docType`. |
| `state` | Int32 | runtime | - | Derived balance state: 0 debtor, 1 creditor, 2 settled. |

## Important reporting rules

- `docID` is polymorphic: use `docType` before choosing a source collection.
- The current ledger running balance is `previousBalance - debtor + creditor`, equivalently `sum(creditor) - sum(debtor)`: negative -> state 0 debtor, positive -> state 1 creditor, zero -> state 2 settled. Displayed balance is the absolute value.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
