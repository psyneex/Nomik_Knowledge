# Scale protocol and print enums

## `PagePrintType`

`printDesign.printType` stores the exact enum-name string:

```text
receiptWithoutCustomer
receiptWithCustomer
receiptExternal
a4Sale
a4ReturnSale
returnSale8cm
a4Purchase
a4ReturnPurchase
goodsTag8cm
goodsTagA4
goodsLabel
```

## `InvoiceFields` values used by print elements

These exact strings may be stored in an embedded `printDesign.fieldFields[].fieldName`. They name invoice values supplied to the print engine and are not top-level fields of `printDesign`:

```text
docNumber
invoiceNumber
totalDiscount
totalTax
totalItems
payable
totalPrice
yourProfit
totalPriceBeforeDiscount
paymentMethod
description
username
regDate
kioskHallName
```

## `PartnerFields` values used by print elements

These exact strings may also be stored as a print element's `fieldName`:

```text
fullName
idCode
phone
cellPhone1
cellPhone2
cardNumber
accountNumber
shebaNumber
address
accountBalance
accountBalanceWithThisInvoice
```

## Scale protocol enums

These enums belong to the hardware payload model `LsgPluItemModel`; they are not separate MongoDB collections. They may be serialized by ordinal in the device protocol, so retain the declared order/value shown.

| Enum | Values (`ordinal:name`) |
|---|---|
| `ScaleModel` | `0:lsg`, `1:oldLsg`, `2:tsg`, `3:plus`, `4:ls6Aclas`, `5:unknown` |
| `PluUnitType` | `0:defaultUnit`, `1:weight`, `2:quantity`, `3:kg`, `4:g`, `5:ton`, `6:lb` |
| `PrintOrNotType` | `0:no`, `1:yes` |
| `PluMode` | `0:normal`, `1:tareOnly` |
| `LsgPaperType` | `0:paper`, `1:label` |
| `LsgBarcodeFormat` | `0:notPrint`, `1:simpleWeightBarcode`, `2:simpleQuantityBarcode`, `3:simpleFixedBarcode`, `4:sumBarcode` |
| `LsgPrintFormat` | `0:notPrint`, `1:simpleLabel`, `2:labelWithDateTime`, `3:labelWithShelfDate`, `4:sumLabel1Item`, `5:sumLabelMoreItems`, `6:receiptWithOfflineBarcodeAnd1LineName`, `7:receiptWithOfflineBarcodeAnd2LineName`, `8:receiptWithSumBarcodeAnd1LineName`, `9:receiptWithSumBarcodeAnd2LineName` |

The print element `barcodeType` and `valueType` are stored as configured strings by the design model. The current repository does not define them as a report-domain MongoDB enum in the shared model package; do not invent allowed values beyond data/config supplied at runtime.
