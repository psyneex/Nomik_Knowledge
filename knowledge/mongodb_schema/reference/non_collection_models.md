# Models that are not fixed business collections

Do not assume that every Dart model maps to MongoDB. The following important models are request, response, UI, local-device, protocol, or separate-registry structures.

| Model / enum | Role | Reporting rule |
|---|---|---|
| `DocsFilterModel`, `ShowDocFor` | API request/filter model | Its fields describe requested filters; map each to the actual collection field documented here. Do not query a `docsFilter` collection. |
| `AccountYearModel` | Database/account-year selector | Selects `dbName`; not an MCN business collection. |
| `DashboardItem`, `DashboardItemType` | Dashboard UI configuration | Not a MongoDB fact source in the MCN schema. |
| `ToolbarSettingsModel` | Client/UI toolbar settings | Not a fixed MCN collection. |
| `SuccessfulServerModel` | Connection/server response | Not a business collection. |
| `PrintSettingsModel` | Local printer settings | Distinct from persisted `printDesign`; do not query `printSettings`. |
| `LsgPluItemModel` and scale protocol enums | Payload sent to scale hardware | Not a collection. Persisted mappings/config are `lsgScaleInfo` and `lsgScaleGoods`. |
| `LsgInvoiceItemModel` | Parsed scale-protocol item | Not the persisted buffer schema; persisted rows use `LSGInvoiceModel` in `lsgOnlineInvoices`. |
| `RegistryModel`, `ModulesModel`, `ExpertModel` | Registry/licensing subsystem | Outside the selected account-year MCN schema. Do not join into ordinary reports without a separately supplied registry schema and database scope. |
| `WarehouseEnterExitModel` | Schema for each dynamic `ware_docs_<warehouseId>` collection | Dynamic collection, not a fixed MCN name. |
| Grid/table configuration maps | UI metadata | Column names inside UI configuration are not proof that a field is stored. |

Field-name enums such as `SaleHeaderModelFields` are code constants for exact serialized names. Their report-relevant members are expanded in the per-collection documents, rather than repeated as value enums.

`GoodsRelations.scaleGoods` is a legacy/logical enum name used by product-merge code; it is not an `MCN` collection. The current physical scale mapping collection is `lsgScaleGoods`. Always prefer the `MCN` list for collection names.
