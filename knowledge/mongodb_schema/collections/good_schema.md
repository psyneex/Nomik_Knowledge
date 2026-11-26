# `good` collection

**Purpose:** Products, dynamic attributes, embedded pricing rows, and flat per-warehouse current stock.

**Primary model/source:** `GoodModel + embedded PriceListModel/PriceFormulaModel` in `nomik_models/lib/models/group_good/good_model.dart`.

**Reporting role:** Business/reporting source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `groupID` | ObjectId | always | goodGroup._id | Owning goods group. |
| `goodName` | String | always | - | Product name. |
| `regDate` | Date | always | - | UTC registration time. |
| `inventory` | Object | legacy/input possible | - | Do not use for reports; current code reconstructs inventory from flat `ware\|<warehouseId>` fields. |
| `priceList` | Array<Object> | optional | embedded | Embedded price-list history/rows. |
| `priceFormula` | Array<Object> | optional | embedded | Embedded quantity-range price formula rows. |
| `atb\|1001` | String | dynamic/default | - | Product code. |
| `atb\|1017` | Number | dynamic/default | - | Price printed/shown on the item. |
| `atb\|1002` | Number | dynamic/default | - | Default sale price. |
| `atb\|1003` | String | dynamic/default | - | Main unit. |
| `atb\|1004` | Boolean | dynamic/default | - | Whether negative inventory is allowed. |
| `atb\|1005` | Number | dynamic/default | - | Order limit. |
| `atb\|1006` | Number | dynamic/default | - | Reorder point. |
| `atb\|1007` | Boolean | dynamic/default | - | Whether the product is taxable; the tax rate/value itself comes from global/document settings. |
| `1008` | Number | dynamic/default | - | Last purchase price. |
| `1019` | Number | dynamic/current | - | Latest purchase price after discount. |
| `1016` | Number | dynamic/current | - | Raw last-purchase average before finalized processing. |
| `1012` | Number | dynamic/default | - | Last purchase average/cost used by reports. |
| `1009` | ObjectId | dynamic/default | partner._id | Last supplier. |
| `1010` | Number | dynamic/default | - | Last selling price. |
| `ware\|<warehouseId>` | Number | one per warehouse | warehouse._id in key suffix | Authoritative cached current quantity for this product in that warehouse. |
| `<attributeId>` | dynamic | user/system-defined | goodGroup.atb[].id | Any other product attribute; type comes from the matching `atb[].dataType`. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `beginningBalance` | Number | input/report runtime | ware_docs_<warehouseId> | Opening stock quantity input; the durable history is a beginning-inventory movement. |
| `beginningPrice` | Number | input-only | ware_docs_<warehouseId>.unitPrice | Opening inventory unit price used when creating the movement. |
| `beginningSupplier` | ObjectId | input-only | partner._id | Opening inventory supplier used on the created movement. |
| `beginningWarehouse` | ObjectId | input-only | warehouse._id | Warehouse chosen for the opening inventory movement. |
| `isGroupActive` | Boolean | runtime | goodGroup.state | Derived from the product group's state. |
| `priceList[].isNewRow / priceFormula[].isNewRow` | Boolean | UI-only | - | Unsaved/new embedded-row marker. |
| `priceList[].userName / priceFormula[].userName` | String | runtime | userGroup.users.userName | Display name resolved from embedded `userId`. |

## Embedded structure: `priceList[] / PriceListModel`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `price1` | Number | always | - | First price value in the captured price-list row. |
| `price2` | Number | always | - | Second price value in the captured price-list row. |
| `inventoryAtAdding` | Number | always | - | Inventory quantity when the row was added. |
| `state` | Int32 | always | state convention | 0 active, 1 inactive. |
| `regDate` | Date | always | - | UTC row creation time. |
| `userId` | ObjectId | always | userGroup.users.id | User who added the row. |

## Embedded structure: `priceFormula[] / PriceFormulaModel`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `from` | Number | always | - | Inclusive lower quantity bound. |
| `to` | Number | always | - | Inclusive upper quantity bound. |
| `price` | Number | always | - | Price applied to the range. |
| `regDate` | Date | always | - | UTC row creation time. |
| `userId` | ObjectId | always | userGroup.users.id | User who added the row. |

## Important reporting rules

- Attribute ids are exact keys. Some system attributes start with `atb|`; cost fields such as `1008` and `1012` intentionally do not.
- Access a known full dynamic key such as `ware|<warehouseId>` directly. The
  executor blocks `$getField`, and a bare `ware|` key is not a wildcard. Never use
  the nested `inventory` object as the authoritative stock source.

### All-warehouse snapshot in the selected database

Flutter supplies the selected account-year/store database dynamically in its local
`dbName` HTTP header. The backend, Qwen Intent, and compiled query never contain it.
When the user requests current inventory across every warehouse and no warehouse
id is known before execution, use two model-planned datasets:

1. Primary query: `collection: "good"` with `pipeline: []`. An inclusion projection
   would remove the tenant's unknown `ware|<24-hex-id>` keys, so the application
   receives the actual dynamic keys from the selected database and filters them
   after execution.
2. Detail query: `collection: "warehouse"` with one `$project` that emits
   `warehouseId: "$_id"` and `warehouseName`. This maps the dynamic key suffixes to
   display names from the same selected database.

The application may normalize only top-level keys matching
`ware|[0-9a-fA-F]{24}` into stable `productName`, `warehouseName`, and `inventory`
rows. This is post-execution shaping of model-requested data, not permission to
invent a warehouse id, use `ware|<warehouseId>` literally, or bypass the validated
compiler and tenant warehouse-catalog resolution.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
