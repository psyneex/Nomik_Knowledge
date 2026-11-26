# `DocType` numeric enum

**Source:** `nomik_models/lib/classes/common_global_fields.dart`.

`docType` is stored as the explicit integer in the table, not as the enum name. It is polymorphic metadata: interpret it before resolving `docID`. Do not assume enum ordinal values in external code; use these declared values.

| Value | Exact enum name | Meaning / source family |
|---:|---|---|
| -1 | `none` | Unknown/no mapped operation; do not infer a source collection. |
| 0 | `beginningInventory` | Opening warehouse inventory. |
| 1 | `beginningBalance` | Opening accounting balance. |
| 2 | `purchase` | Purchase document. |
| 3 | `returnPurchase` | Purchase-return document. |
| 4 | `editPurchase` | Purchase edit adjustment. |
| 5 | `deletePurchase` | Legacy purchase deletion adjustment. |
| 6 | `sell` | Sale document. |
| 7 | `editSell` | Sale edit adjustment. |
| 8 | `deleteSell` | Legacy sale deletion adjustment. |
| 9 | `returnSell` | Sales-return document. |
| 10 | `editReturnSell` | Sales-return edit adjustment. |
| 11 | `deleteReturnSell` | Legacy sales-return deletion adjustment. |
| 12 | `getCashInSell` | Cash receipt recorded as part of a sale. |
| 13 | `payCashInReturnSell` | Cash payment recorded as part of a sales return. |
| 14 | `stockTaking` | Stocktaking adjustment. |
| 15 | `editInventory` | Direct inventory edit. |
| 16 | `transferToAnotherWarehouse` | General/legacy inter-warehouse transfer. |
| 17 | `getCash` | Cash receipt document. |
| 18 | `getBank` | Bank receipt document. |
| 19 | `payCash` | Cash payment document. |
| 20 | `payBank` | Bank payment document. |
| 21 | `editGetCash` | Edit of a cash receipt. |
| 22 | `editGetBank` | Edit of a bank receipt. |
| 23 | `editPayCash` | Edit of a cash payment. |
| 24 | `editPayBank` | Edit of a bank payment. |
| 25 | `deleteGetCash` | Deletion/reversal of a cash receipt. |
| 26 | `deleteGetBank` | Deletion/reversal of a bank receipt. |
| 27 | `deletePayCash` | Deletion/reversal of a cash payment. |
| 28 | `deletePayBank` | Deletion/reversal of a bank payment. |
| 29 | `transferMoney` | Cash/bank transfer document. |
| 30 | `stockOutTransfer` | Outbound stock-transfer document. |
| 31 | `stockInTransfer` | Inbound stock-transfer document. |
| 32 | `getCheck` | Received-cheque document. |
| 33 | `editGetCheck` | Edit of a received cheque. |
| 34 | `deleteGetCheck` | Deletion/reversal of a received cheque. |
| 35 | `payCheck` | Issued-cheque document. |
| 36 | `editPayCheck` | Edit of an issued cheque. |
| 37 | `deletePayCheck` | Deletion/reversal of an issued cheque. |
| 38 | `returnGetCheck` | Return/bounce-related received-cheque operation. |
| 39 | `clearedGetCheck` | Clearing a received cheque. |
| 40 | `clearedPayCheck` | Clearing an issued cheque. |
| 41 | `issueCustomerCheck` | Issue/assign a customer cheque. |
| 42 | `reissueCheck` | Reissue a cheque. |
| 43 | `returnCustomerCheck` | Return a customer cheque. |
| 44 | `returnIssuedCheck` | Return an issued cheque. |
| 45 | `editCredit` | Partner credit adjustment. |
| 46 | `voidSalesDocument` | Void a sale; archived source is `voidedSaleHeader`. |
| 47 | `voidPurchaseDocument` | Void a purchase; archived source is `voidedPurchaseHeader`. |
| 48 | `voidReturnSaleDocument` | Void a sales return; archived source is `voidedReturnSaleHeader`. |
| 49 | `voidReturnPurchaseDocument` | Void a purchase return; archived source is `voidedReturnPurchaseHeader`. |

## Join rule

A single unconditional `$lookup` from a ledger or warehouse movement to one document collection is incorrect. First `$match` the requested movements, branch/group by `docType` if a source join is required, then join only the appropriate collection. For void values 46–49 use the corresponding voided archive header.
