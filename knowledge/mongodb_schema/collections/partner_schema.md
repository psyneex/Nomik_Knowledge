# `partner` collection

**Purpose:** Business partners: customers, suppliers, or both.

**Primary model/source:** `PartnerModel` in `nomik_models/lib/models/business_partners/partner_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `groupIDs` | Array<ObjectId> | nullable | customerGroup._id | Customer-group memberships. |
| `type` | Int32 | always | partner type convention | 0 customer, 1 supplier, 2 both customer and supplier. |
| `naturalOrLegal` | Int32 | always | partner identity convention | 0 natural person, 1 legal entity. |
| `fullName` | String | always | - | Partner/person/company name. |
| `gender` | Int32 | always | partner gender convention | 0 man, 1 woman; other values have no current display meaning. |
| `dateOfBirth` | Date | nullable | - | Birth date for a natural person or foundation date for a legal entity. |
| `idCode` | String | nullable | - | National/identity or economic code. |
| `phone` | String | nullable | - | Landline phone. |
| `cellPhone1` | String | nullable | - | Primary mobile. |
| `cellPhone2` | String | nullable | - | Secondary mobile. |
| `cardNumber` | String | nullable | - | Card number. |
| `accountNumber` | String | nullable | - | Bank account number. |
| `shebaNumber` | String | nullable | - | IBAN/Sheba number. |
| `address` | String | nullable | - | Address. |
| `creditLimit` | Number | current schema | - | Configured credit ceiling. |
| `availableCredit` | Number | current schema | subsidiaryLedgerPartnerCredit | Cached/maintained available credit. |
| `state` | Int32 | always | state convention | 0 active, 1 inactive. |
| `regDate` | Date | always | - | UTC registration time. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `groupNames` | String | runtime | customerGroup.groupName | Resolved membership names. |
| `accountBalance` | Number | runtime | subsidiaryLedgerPartner | Account balance derived from partner ledger. |
| `beginningAccount` | Number | input-only | subsidiaryLedgerPartner | Opening amount used to create an opening ledger row. |
| `beginningAccountDebtor` | Boolean | input-only | subsidiaryLedgerPartner | Opening balance direction. |
| `balanceOfThisInvoice` | Number | runtime | - | UI/document calculation value. |
| `rowInGrid` | Int32 | UI-only | - | UI row index, not stored. |

## Important reporting rules

- Do not filter current partner balance on `partner.accountBalance`; aggregate `subsidiaryLedgerPartner` unless an endpoint explicitly materializes a runtime value.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
