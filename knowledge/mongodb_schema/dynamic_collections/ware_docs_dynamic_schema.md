# Dynamic warehouse movement collections: `ware_docs_<warehouseId>`

## Physical naming rule

For every document in `warehouse` with `_id = ObjectId("X")`, its warehouse movement collection is named exactly:

```text
ware_docs_X
```

where `X` is the 24-character hexadecimal ObjectId text without `ObjectId(...)`. Example:

```text
warehouse._id = ObjectId("66f01234567890abcdef1234")
collection     = ware_docs_66f01234567890abcdef1234
```

The collection name is dynamic and therefore is not an `MCN` enum member. The warehouse creation/deletion service creates or drops the corresponding collection. Construct the name only from a validated `warehouse._id` obtained from the database; never from arbitrary user text.

## Current quantity versus movement history

- Current product quantity is cached on the `good` document in the flat field `ware|<warehouseId>`.
- Historical stock entries/exits are separate documents in `ware_docs_<warehouseId>`.
- Use the flat `good` field for a current-stock snapshot when no movement history is required.
- Use the dynamic collection for time ranges, running balances, movement types, source documents, partners, or users.
- The possible nested `good.inventory` value is legacy/input-oriented and is not the authoritative current-stock source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | Movement identifier and deterministic tie-breaker. |
| `goodID` | ObjectId | always | `good._id` | Product whose stock changed. |
| `docType` | Int32/Int64 | always | `DocType.value` | Operation that created the movement. Interpret before resolving `docID`. |
| `enterCount` | Number | only when positive | - | Quantity entering this warehouse. Missing normally means zero. |
| `exitCount` | Number | only when positive | - | Quantity leaving this warehouse. Missing normally means zero. |
| `unitPrice` | Number | only when positive | source document/cost | Unit valuation attached to the movement. Missing is not proof of zero-value inventory. |
| `docID` | ObjectId | operation-dependent | collection selected by `docType` | Source header/document id. Omitted for `beginningInventory` and `editInventory`. |
| `sourceDetailID` | ObjectId | nullable key | source detail `_id` | Exact source line when the operation has a known detail row. |
| `partnerID` | ObjectId | always in current serializer | `partner._id` | Customer/supplier associated with the movement model. Interpret relevance from `docType`. |
| `regDate` | Date | always | - | UTC effective/registration time of the stock movement. |
| `userID` | ObjectId | nullable key | `userGroup.users.id` | User responsible for the movement; null is possible. |

`warehouseID` is present in the Dart runtime model but is **not serialized into each movement document**; infer it from the collection-name suffix.

## Runtime/calculated fields

| Field | Source | Meaning |
|---|---|---|
| `balance` | running sum | Cumulative `enterCount - exitCount` in `regDate`, `_id` order. |
| `explanation` | `docType` plus source | Human-readable movement description. |
| `partnerName` | `partner.fullName` | Resolved partner name. |
| `userName` | `userGroup.users.userName` | Resolved embedded user name. |
| `warehouseID` | collection suffix | Warehouse ObjectId reconstructed by the application. |

## `docType` source families

Read `../enums/doc_type_enum.md` for every numeric value. Common inventory-relevant mappings are:

| Value | Name | Source family / `docID` interpretation |
|---:|---|---|
| 0 | `beginningInventory` | Opening inventory; normally no `docID`. |
| 2, 4, 5 | purchase/edit/delete purchase | Purchase family; source may now be in active or voided purchase collections. |
| 3 | `returnPurchase` | Purchase-return family. |
| 6, 7, 8 | sale/edit/delete sale | Sale family. |
| 9, 10, 11 | sales return/edit/delete return | Sales-return family. |
| 14 | `stockTaking` | `stockTakingHeader`; `sourceDetailID` can identify its detail. |
| 15 | `editInventory` | Direct inventory adjustment; normally no `docID`. |
| 16 | `transferToAnotherWarehouse` | Legacy/general warehouse transfer family. |
| 30 | `stockOutTransfer` | `stockOutTransferHeader`. |
| 31 | `stockInTransfer` | `stockInTransferHeader`. |
| 46 | `voidSalesDocument` | Voiding effect associated with `voidedSaleHeader`. |
| 47 | `voidPurchaseDocument` | Voiding effect associated with `voidedPurchaseHeader`. |
| 48 | `voidReturnSaleDocument` | Voiding effect associated with `voidedReturnSaleHeader`. |
| 49 | `voidReturnPurchaseDocument` | Voiding effect associated with `voidedReturnPurchaseHeader`. |

Because old/edit/void operations can relocate a business document into an archive collection, do not blindly lookup only the active collection. Use `docType` and the requested event semantics; if historical compatibility requires an active/archive fallback, filter the movement first and perform only targeted id lookups.

## Running balance

For a single warehouse/product, match first, then order by `regDate` and `_id` and compute:

```text
delta   = ifNull(enterCount, 0) - ifNull(exitCount, 0)
balance = cumulative sum(delta)
```

Always include `_id` as a deterministic secondary sort key. Do not derive stock by summing `unitPrice`.

## Performance rules

- Resolve the warehouse id and exact collection name before setting the Smart Report request's `collection` or `$unionWith` target; the endpoint verifies that the warehouse exists.
- With a warehouse filter, query only its one dynamic collection.
- Put `goodID`, `docType`, `partnerID`, and/or `regDate` predicates in the first `$match` when supplied.
- Look up `good`, `partner`, user, and source-document names only after the native movement set is reduced.
- When multiple warehouses are explicitly requested, enumerate exact warehouse ids and run/union individually filtered branches. There is no single `ware_docs` collection.
