# Collection relationships and join keys

This is a navigation map, not permission to perform every join. Apply `query_planning_and_performance.md` and omit joins that the requested filter/output does not need.

| From field | Target | Cardinality / special rule |
|---|---|---|
| Any documented `userID`, `finalizedUserID`, `voidedUserID`, `openUserID`, `receivingUserID` | `userGroup.users.id` | Users are embedded. Unwind/filter the target array or use a narrow lookup pipeline; target is `id`, not `_id`. |
| `good.groupID`, detail `goodGroupID` | `goodGroup._id` | Many goods/lines to one group. |
| `good.<dynamicAttributeId>` | `goodGroup.atb[].id` definition | The definition supplies name and data type; the id is a field key, not a stored relation value. |
| `good.1009` | `partner._id` | Last supplier ObjectId. |
| `good['ware|<warehouseId>']` | `warehouse._id` encoded in key | Current quantity cache; suffix identifies warehouse. |
| `ware_docs_<warehouseId>.goodID` | `good._id` | Dynamic warehouse history. |
| document header `customerID` | `partner._id` | Sale/customer side. |
| document header `supplierID` | `partner._id` | Purchase/supplier side. |
| `partner.groupIDs[]` | `customerGroup._id` | Many-to-many group membership. |
| header `warehouseID` | `warehouse._id` | Document warehouse. |
| sale header `posId` / accounting `posID` | `cash._id` | Note exact capitalization differs by model. |
| sale header `getByBankId1`, `getByBankId2` | `bank._id` | Nullable bank payment channels. |
| detail `headerID` | its paired header `_id` | Active detail joins active header; voided detail joins voided header. |
| sale detail `goodID` | `good._id` | Sold product. |
| purchase/return detail `goodID` | `good._id` | Purchased/returned product. |
| `returnSaleDetail.saleDetailID` | original `saleDetail._id` | Original sale line used by a sales return. |
| stock transfer detail `headerID` | matching stock transfer header `_id` | Keep in/out families separate. |
| `stockTakingDetail.headerID` | `stockTakingHeader._id` | Count session. |
| ledger `subjectID` | collection-specific owner | Partner, partner-credit, cash, or bank according to the physical ledger collection. |
| ledger `docID` | selected by `docType` | Polymorphic; never lookup before interpreting `docType`. |
| `checkHistory.checkID` | `getCheck._id` or `payCheck._id` | Context/operation selects cheque side. Not the same meaning as header idempotency `checkID`. |
| `lsgScaleGoods.goodID` | `good._id` | Product-to-scale mapping. |
| `lsgScaleGoods.scaleID` | `lsgScaleInfo.scaleID` | Numeric application id, not ObjectId. |
| `lsgOnlineInvoices.(scaleID, plu)` | `lsgScaleGoods.(scaleID, pluNo)` | Compound logical mapping from short-lived scale read to product. |
| `saleHeader.kioskHallId` | `kioskSettings.kioskHalls.id` | Embedded hall id. |

## Header/detail pairs

| Header | Detail | Archive header | Archive detail |
|---|---|---|---|
| `saleHeader` | `saleDetail` | `voidedSaleHeader` | `voidedSaleDetail` |
| `purchaseHeader` | `purchaseDetail` | `voidedPurchaseHeader` | `voidedPurchaseDetail` |
| `returnSaleHeader` | `returnSaleDetail` | `voidedReturnSaleHeader` | `voidedReturnSaleDetail` |
| `returnPurchaseHeader` | `returnPurchaseDetail` | `voidedReturnPurchaseHeader` | `voidedReturnPurchaseDetail` |
| `selectionListHeader` | `selectionListDetail` | - | - |
| `goodsPrintListHeader` | `goodsPrintListDetail` | - | - |
| `stockOutTransferHeader` | `stockOutTransferDetail` | - | - |
| `stockInTransferHeader` | `stockInTransferDetail` | - | - |
| `stockTakingHeader` | `stockTakingDetail` | - | - |
