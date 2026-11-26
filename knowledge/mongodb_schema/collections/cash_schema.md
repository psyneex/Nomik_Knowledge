# `cash` collection

**Purpose:** POS/cash-register definitions.

**Primary model/source:** `CashModel` in `nomik_models/lib/models/cash/cash_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `cashName` | String | always | - | Cash/POS name. |
| `hwid` | String | optional | client hardware | Bound hardware id; maintained separately from the normal model serialization. |
| `justForSale` | Boolean | always | - | Whether the register is restricted to sales. |
| `forAndroid` | Boolean | always | - | Whether intended for Android clients. |
| `warehouseID` | ObjectId | always | warehouse._id | Default warehouse for the register. |
| `state` | Int32 | always | state convention | 0 active, 1 inactive. |
| `regDate` | Date | always | - | UTC registration time. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `accountBalance` | Number | runtime | subsidiaryLedgerCash | Balance calculated from cash ledger entries. |
| `warehouseName` | String | runtime | warehouse.warehouseName | Resolved default warehouse name. |
| `rowInGrid` | Int32 | UI-only | - | UI row index, not a database field. |

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
