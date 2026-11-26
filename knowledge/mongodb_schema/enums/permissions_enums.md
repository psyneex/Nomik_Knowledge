# User-group permission enums

**Source:** `nomik_models/lib/models/user_group/user_group_model.dart`.

`userGroup.permissions[].section` is stored as the exact `PermissionsSection.name` string. Current valid names are:

```text
non
goods
quickGoods
selectionList
goodsInfoPrintList
goodsPriceList
priceFormula
editGoodsCount
showPurchasePrice
customerGroup
partner
partnerAddCredit
purchase
returnPurchase
sale
manualDiscountAndChangePriceInSale
saleSettings
returnSale
returnSaleWithDoc
profitAndLossReport
posSalesReport
posHandoverReport
getMoney
getBank
getCheck
payMoney
payBank
payCheck
transferMoney
subsidiaryLedger
sepidarIntegration
printDesign
stockInTransfer
stockOutTransfer
stockTaking
kiosk
scaleSettings
```

Each permission object stores Boolean operation fields. `OperationType` defines their exact names: `fullAccess`, `save`, `finalize`, `edit`, `delete`, `report`.

Permissions are authorization/configuration data. They should not be joined into ordinary commercial reports unless the report is specifically about access control.
