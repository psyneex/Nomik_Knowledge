# Authoritative fixed collection names (`MCN`)

**Source:** `nomik_models/lib/classes/common_global_fields.dart`.

The current enum declares `64` fixed physical collections, excluding `dbName`. `dbName` selects the account-year database and is not a collection. Dynamic `ware_docs_<warehouseId>` collections are documented separately.

| # | Exact collection name | Schema file |
|---:|---|---|
| 1 | `globalSettings` | [`../collections/global_settings_schema.md`](../collections/global_settings_schema.md) |
| 2 | `docNumbers` | [`../collections/doc_numbers_schema.md`](../collections/doc_numbers_schema.md) |
| 3 | `salesroomInfo` | [`../collections/salesroom_info_schema.md`](../collections/salesroom_info_schema.md) |
| 4 | `support` | [`../collections/support_schema.md`](../collections/support_schema.md) |
| 5 | `userGroup` | [`../collections/user_group_schema.md`](../collections/user_group_schema.md) |
| 6 | `userLoginLog` | [`../collections/user_login_log_schema.md`](../collections/user_login_log_schema.md) |
| 7 | `cash` | [`../collections/cash_schema.md`](../collections/cash_schema.md) |
| 8 | `posHandover` | [`../collections/pos_handover_schema.md`](../collections/pos_handover_schema.md) |
| 9 | `bank` | [`../collections/bank_schema.md`](../collections/bank_schema.md) |
| 10 | `goodGroup` | [`../collections/good_group_schema.md`](../collections/good_group_schema.md) |
| 11 | `good` | [`../collections/good_schema.md`](../collections/good_schema.md) |
| 12 | `mainUnitSetting` | [`../collections/main_unit_setting_schema.md`](../collections/main_unit_setting_schema.md) |
| 13 | `warehouse` | [`../collections/warehouse_schema.md`](../collections/warehouse_schema.md) |
| 14 | `customerGroup` | [`../collections/customer_group_schema.md`](../collections/customer_group_schema.md) |
| 15 | `partner` | [`../collections/partner_schema.md`](../collections/partner_schema.md) |
| 16 | `subsidiaryLedgerPartner` | [`../collections/subsidiary_ledger_partner_schema.md`](../collections/subsidiary_ledger_partner_schema.md) |
| 17 | `subsidiaryLedgerPartnerCredit` | [`../collections/subsidiary_ledger_partner_credit_schema.md`](../collections/subsidiary_ledger_partner_credit_schema.md) |
| 18 | `subsidiaryLedgerCash` | [`../collections/subsidiary_ledger_cash_schema.md`](../collections/subsidiary_ledger_cash_schema.md) |
| 19 | `subsidiaryLedgerBank` | [`../collections/subsidiary_ledger_bank_schema.md`](../collections/subsidiary_ledger_bank_schema.md) |
| 20 | `purchaseHeader` | [`../collections/purchase_header_schema.md`](../collections/purchase_header_schema.md) |
| 21 | `purchaseDetail` | [`../collections/purchase_detail_schema.md`](../collections/purchase_detail_schema.md) |
| 22 | `voidedPurchaseHeader` | [`../collections/voided_purchase_header_schema.md`](../collections/voided_purchase_header_schema.md) |
| 23 | `voidedPurchaseDetail` | [`../collections/voided_purchase_detail_schema.md`](../collections/voided_purchase_detail_schema.md) |
| 24 | `goodPriceHistory` | [`../collections/good_price_history_schema.md`](../collections/good_price_history_schema.md) |
| 25 | `goodCostRebuildJob` | [`../collections/good_cost_rebuild_job_schema.md`](../collections/good_cost_rebuild_job_schema.md) |
| 26 | `returnPurchaseHeader` | [`../collections/return_purchase_header_schema.md`](../collections/return_purchase_header_schema.md) |
| 27 | `returnPurchaseDetail` | [`../collections/return_purchase_detail_schema.md`](../collections/return_purchase_detail_schema.md) |
| 28 | `voidedReturnPurchaseHeader` | [`../collections/voided_return_purchase_header_schema.md`](../collections/voided_return_purchase_header_schema.md) |
| 29 | `voidedReturnPurchaseDetail` | [`../collections/voided_return_purchase_detail_schema.md`](../collections/voided_return_purchase_detail_schema.md) |
| 30 | `printDesign` | [`../collections/print_design_schema.md`](../collections/print_design_schema.md) |
| 31 | `saleHeader` | [`../collections/sale_header_schema.md`](../collections/sale_header_schema.md) |
| 32 | `saleDetail` | [`../collections/sale_detail_schema.md`](../collections/sale_detail_schema.md) |
| 33 | `voidedSaleHeader` | [`../collections/voided_sale_header_schema.md`](../collections/voided_sale_header_schema.md) |
| 34 | `voidedSaleDetail` | [`../collections/voided_sale_detail_schema.md`](../collections/voided_sale_detail_schema.md) |
| 35 | `returnSaleHeader` | [`../collections/return_sale_header_schema.md`](../collections/return_sale_header_schema.md) |
| 36 | `returnSaleDetail` | [`../collections/return_sale_detail_schema.md`](../collections/return_sale_detail_schema.md) |
| 37 | `voidedReturnSaleHeader` | [`../collections/voided_return_sale_header_schema.md`](../collections/voided_return_sale_header_schema.md) |
| 38 | `voidedReturnSaleDetail` | [`../collections/voided_return_sale_detail_schema.md`](../collections/voided_return_sale_detail_schema.md) |
| 39 | `saleSettings` | [`../collections/sale_settings_schema.md`](../collections/sale_settings_schema.md) |
| 40 | `quickGoodsSelection` | [`../collections/quick_goods_selection_schema.md`](../collections/quick_goods_selection_schema.md) |
| 41 | `kioskGoods` | [`../collections/kiosk_goods_schema.md`](../collections/kiosk_goods_schema.md) |
| 42 | `kioskInactiveGoods` | [`../collections/kiosk_inactive_goods_schema.md`](../collections/kiosk_inactive_goods_schema.md) |
| 43 | `kioskSettings` | [`../collections/kiosk_settings_schema.md`](../collections/kiosk_settings_schema.md) |
| 44 | `getCash` | [`../collections/get_cash_schema.md`](../collections/get_cash_schema.md) |
| 45 | `getBank` | [`../collections/get_bank_schema.md`](../collections/get_bank_schema.md) |
| 46 | `getCheck` | [`../collections/get_check_schema.md`](../collections/get_check_schema.md) |
| 47 | `payCash` | [`../collections/pay_cash_schema.md`](../collections/pay_cash_schema.md) |
| 48 | `payBank` | [`../collections/pay_bank_schema.md`](../collections/pay_bank_schema.md) |
| 49 | `payCheck` | [`../collections/pay_check_schema.md`](../collections/pay_check_schema.md) |
| 50 | `checkHistory` | [`../collections/check_history_schema.md`](../collections/check_history_schema.md) |
| 51 | `transferMoney` | [`../collections/transfer_money_schema.md`](../collections/transfer_money_schema.md) |
| 52 | `selectionListHeader` | [`../collections/selection_list_header_schema.md`](../collections/selection_list_header_schema.md) |
| 53 | `selectionListDetail` | [`../collections/selection_list_detail_schema.md`](../collections/selection_list_detail_schema.md) |
| 54 | `goodsPrintListHeader` | [`../collections/goods_print_list_header_schema.md`](../collections/goods_print_list_header_schema.md) |
| 55 | `goodsPrintListDetail` | [`../collections/goods_print_list_detail_schema.md`](../collections/goods_print_list_detail_schema.md) |
| 56 | `stockOutTransferHeader` | [`../collections/stock_out_transfer_header_schema.md`](../collections/stock_out_transfer_header_schema.md) |
| 57 | `stockOutTransferDetail` | [`../collections/stock_out_transfer_detail_schema.md`](../collections/stock_out_transfer_detail_schema.md) |
| 58 | `stockInTransferHeader` | [`../collections/stock_in_transfer_header_schema.md`](../collections/stock_in_transfer_header_schema.md) |
| 59 | `stockInTransferDetail` | [`../collections/stock_in_transfer_detail_schema.md`](../collections/stock_in_transfer_detail_schema.md) |
| 60 | `stockTakingHeader` | [`../collections/stock_taking_header_schema.md`](../collections/stock_taking_header_schema.md) |
| 61 | `stockTakingDetail` | [`../collections/stock_taking_detail_schema.md`](../collections/stock_taking_detail_schema.md) |
| 62 | `lsgScaleInfo` | [`../collections/lsg_scale_info_schema.md`](../collections/lsg_scale_info_schema.md) |
| 63 | `lsgScaleGoods` | [`../collections/lsg_scale_goods_schema.md`](../collections/lsg_scale_goods_schema.md) |
| 64 | `lsgOnlineInvoices` | [`../collections/lsg_online_invoices_schema.md`](../collections/lsg_online_invoices_schema.md) |
