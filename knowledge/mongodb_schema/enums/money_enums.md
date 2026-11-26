# Money-document enums

**Source:** `nomik_models/lib/models/accounting/get_pay_money_model.dart`.

`GetPayMoneyType` is stored in the shared model's `type` field as the exact enum-name string. Every type also has its own physical collection.

| Stored string | Physical collection | Direction / channel |
|---|---|---|
| `getCash` | `getCash` | Receipt through cash/POS (`posID`). |
| `getBank` | `getBank` | Receipt through bank (`bankID`). |
| `payCash` | `payCash` | Payment through cash/POS (`posID`). |
| `payBank` | `payBank` | Payment through bank (`bankID`). |

Use the physical collection as the primary scope and optionally validate `type` for data quality. Do not store/query numeric enum ordinals for these values.
