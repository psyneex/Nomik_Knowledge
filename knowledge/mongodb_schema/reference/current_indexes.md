# Explicit indexes created by the current service

**Source:** `SupportRestApi.createCollectionIndexes` in `nomik_api_service/lib/rest_api/support/support.dart`, plus warehouse creation in `rest_api/warehouse/warehouse.dart`.

This file records indexes the current source attempts to create. `_id` indexes are implicit and omitted. A deployed database can differ if migration/index creation has not run or failed; verify critical pipelines with `listIndexes` and `explain('executionStats')`. Do not invent an index from a schema field.

Index key order below is significant. All listed keys are ascending (`1`).

| Collection(s) | Explicit index keys |
|---|---|
| `userLoginLog` | `(userID)`, `(posID)` |
| `goodGroup` | `(pgID)`, `(groupName)` |
| `good` | `(groupID)`, `(goodName)`, `(1009)`, `(ware|<defaultWarehouseId>)`, and one single-field index for every attribute returned by `getAllCodeAtbsI` |
| `partner` | `(type)`, `(fullName)`, `(groupIDs)` |
| `customerGroup` | `(groupName)` |
| `subsidiaryLedgerPartner`, `subsidiaryLedgerPartnerCredit`, `subsidiaryLedgerCash`, `subsidiaryLedgerBank` | `(subjectID)`, `(regDate)` |
| `purchaseHeader`, `voidedPurchaseHeader` | `(finalized)`, `(supplierID)`, `(warehouseID)`, `(docNumber)`, `(invoiceNumber)`, `(regDate)`, `(userID)`, `(finalizedUserID)`, `(voidedUserID)`, `(finalized, regDate)`, `(supplierID, regDate)`, `(finalized, supplierID, regDate)`, `(finalized, warehouseID, regDate)`; voided additionally `(voidedDate)` |
| `purchaseDetail`, `voidedPurchaseDetail` | `(headerID)`, `(goodID)`, `(goodGroupID)`, `(headerID, goodID)`, `(headerID, goodGroupID)`, `(goodID, headerID)`, `(goodGroupID, headerID)` |
| `goodPriceHistory` | `(goodID, effectiveDate)`; unique `(sourceType, sourceDocID, goodID)` |
| `goodCostRebuildJob` | `(status, createdDate)`; unique `(kind, goodID, sourceDocID)` |
| `returnPurchaseHeader`, `voidedReturnPurchaseHeader` | `(finalized)`, `(supplierID)`, `(warehouseID)`, `(docNumber)`, `(regDate)`, `(userID)`, `(finalized, regDate)`, `(supplierID, regDate)`, `(finalized, supplierID, regDate)`, `(finalized, warehouseID, regDate)`; voided additionally `(voidedDate)`, `(voidedUserID)` |
| `returnPurchaseDetail`, `voidedReturnPurchaseDetail` | `(headerID)`, `(goodID)`, `(goodGroupID)`, `(headerID, goodID)`, `(headerID, goodGroupID)`, `(goodID, headerID)`, `(goodGroupID, headerID)` |
| `saleHeader`, `voidedSaleHeader` | `(finalized)`, `(customerID)`, `(docNumber)`, `(invoiceNumber)`, `(regDate)`, `(userID)`, `(posId)`, `(warehouseID)`, `(getByBankId1)`, `(finalized, regDate)`, `(customerID, regDate)`; voided additionally `(voidedDate)`, `(voidedUserID)` |
| `saleDetail`, `voidedSaleDetail` | `(headerID)`, `(goodGroupID)`, `(goodID)`, `(headerID, goodID)`, `(headerID, goodGroupID)`, `(goodID, inventoryEffectDate)`, `(goodID, profitSourceDocID)` |
| `returnSaleHeader`, `voidedReturnSaleHeader` | `(finalized)`, `(customerID)`, `(docNumber)`, `(regDate)`, `(userID)`, `(warehouseID)`, `(payByBankId)`, `(posId)`, `(saleHeaderID)`, `(finalized, regDate)`, `(customerID, regDate)`, `(finalized, customerID, regDate)`, `(finalized, warehouseID, regDate)`; voided additionally `(voidedDate)`, `(voidedUserID)` |
| `returnSaleDetail`, `voidedReturnSaleDetail` | `(headerID)`, `(goodID)`, `(goodGroupID)`, `(headerID, goodID)`, `(headerID, goodGroupID)`, `(goodID, headerID)`, `(goodGroupID, headerID)` |
| `getCash`, `payCash`, `getBank`, `payBank` | `(docNumber)`, `(partnerID)`, `(posID)`, `(bankID)`, `(docDate)`, `(regDate)`, `(type)`, `(userID)` |
| `getCheck`, `payCheck` | `(docNumber)`, `(partnerID)`, `(bankID)`, `(checkDate)`, `(regDate)`, `(type)`, `(userID)` |
| `checkHistory` | `(checkID)`, `(userID)` |
| `transferMoney` | `(docNumber)`, `(fromPosID)`, `(fromBankID)`, `(toPosID)`, `(toBankID)`, `(regDate)`, `(userID)` |
| `selectionListHeader`, `goodsPrintListHeader` | `(regDate)`, `(userID)` |
| `selectionListDetail`, `goodsPrintListDetail` | `(headerID)`, `(goodID)` |
| `stockOutTransferHeader`, `stockInTransferHeader` | `(docNumber)`, `(warehouseID)`, `(partnerID)`, `(regDate)`, `(finalized)`, `(userID)` |
| `stockOutTransferDetail`, `stockInTransferDetail` | `(headerID)`, `(goodID)` |
| `stockTakingHeader` | `(docNumber)`, `(warehouseID)`, `(startDate)`, `(finalized)`, `(openUserID)`, `(finalizedUserID)` |
| `stockTakingDetail` | `(headerID)`, `(goodGroupID)`, `(goodID)`, `(userID)`, `(posID)` |
| `posHandover` | `(receivingUserID)`, `(transferMoneyToBankID)`, `(transferMoneyToPosID)` |
| `lsgScaleGoods` | `(goodID)`, `(pluNo)`, `(scaleID)` |
| every `ware_docs_<warehouseId>` | `(goodID)`, `(goodID, regDate)`, `(docID, docType)` |

## Planning implications

- An index on one field does not make a different multi-field filter optimal. Respect compound key prefixes.
- Separate single-field indexes are not equivalent to a purpose-built compound index; MongoDB may choose intersection or one index depending on cardinality.
- The service's collection-start decisions align with major header/date and detail/product indexes. Preserve the early native `$match` so these indexes can be used.
- Dynamic product code attributes receive indexes only if the attribute discovery routine classifies them as code attributes.
- The current-stock cache index is created explicitly only for the default warehouse; another `ware|<warehouseId>` field is not guaranteed indexed.
