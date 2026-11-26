# `customerGroup` collection

**Purpose:** Customer grouping, pricing level, threshold rules, and one settings sentinel stored in the same collection.

**Primary model/source:** `CustomerGroupModel + settings sentinel document` in `nomik_models/lib/models/business_partners/customer_group_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `groupName` | String | always | - | Group name. The exact value `settings` identifies the special settings document and is not a customer group. |
| `defaultSalePrice` | String | group rows/nullable | good dynamic field id | Default sale-price attribute id for members. |
| `level` | Int32 | group rows/nullable | - | Group level/order. |
| `inOnePurchase` | Number | group rows/nullable | - | Single-purchase threshold. |
| `inATimePeriod` | Int32 | group rows/nullable | - | Number of months in the time-window rule. |
| `amountInTimePeriod` | Number | group rows/nullable | - | Required amount within the configured period. |
| `inTotal` | Number | group rows/nullable | - | Lifetime/total amount threshold. |
| `autoGroupingByDiscount` | Boolean | settings sentinel only | BusinessPartnersSettingsFields | Whether customer grouping by discount is automatic. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `defaultSalePriceName` | String | runtime | goodGroup.atb.name | Display name resolved for `defaultSalePrice`; the current save path removes this field before insert. |
| `rowInGrid` | Int32 | UI-only | - | UI row index. |

## Important reporting rules

- Exclude `{groupName: 'settings'}` from customer-group lists and joins unless the request is specifically about business-partner settings.
- The current endpoint writes the supplied map after removing `defaultSalePriceName`, so legacy extra keys can exist; use the documented fields as canonical.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
