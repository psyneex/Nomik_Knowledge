# `getCheck` collection

**Purpose:** Check document collection for `getCheck`.

**Primary model/source:** `GetPayCheckModel` in `nomik_models/lib/models/accounting/get_pay_check_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `type` | String | always | GetPayCheckType.name | `getCheck` for received checks or `payCheck` for issued checks; also separated physically. |
| `situation` | Int32/Int64 | always | GetPayCheckSituation.value | Current lifecycle state; values are numeric, not enum names. |
| `docNumber` | Int32/Int64 | always | - | Business check document number. |
| `partnerID` | ObjectId | nullable | partner._id | Original counterparty. |
| `assignedToPartnerID` | ObjectId | nullable | partner._id | Partner currently assigned/endorsed the check. |
| `bankID` | ObjectId | nullable | bank._id | Related bank account when applicable. |
| `bankName` | String | always/current | - | Bank name stored on the check as a snapshot/text value. |
| `checkSerial` | String | always | - | Printed/physical check serial. |
| `sayadID` | String | always | - | Sayad identifier. |
| `amount` | Number | always | - | Check amount. |
| `checkDate` | Date | always | - | Due/maturity date. |
| `description` | String | nullable | - | Free-text description. |
| `clearedToBankID` | ObjectId | nullable | bank._id | Bank account receiving the cleared check. |
| `clearedToPosID` | ObjectId | nullable | cash._id | Cash/POS account receiving the cleared check. |
| `userID` | ObjectId | always | userGroup.users.id | Registering user. |
| `regDate` | Date | always | - | UTC registration time. |
| `canEditOrDelete` | Boolean | stored/current | - | Application-maintained permission/state flag for edit/delete eligibility. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `partnerName` | String | runtime | partner.fullName | Resolved original partner name. |
| `assignedToPartnerName` | String | runtime | partner.fullName | Resolved assignee partner name. |
| `clearedToBankName` | String | runtime | bank.bankName | Resolved clearing bank name. |
| `clearedToPosName` | String | runtime | cash.cashName | Resolved clearing POS name. |
| `username` | String | runtime | userGroup.users.id | User name produced by looking up `userID` in the embedded users array. |

## Important reporting rules

- Although the model is shared, `getCheck` is a separate physical collection.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
