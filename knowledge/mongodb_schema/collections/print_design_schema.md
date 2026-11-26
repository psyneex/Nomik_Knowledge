# `printDesign` collection

**Purpose:** Persisted print-layout definitions. This is configuration, not a transactional reporting source.

**Primary model/source:** `DesignPrintModel and embedded design models` in `nomik_models/lib/models/print/design_print_model.dart`.

**Reporting role:** Configuration or operational collection; normally not a business reporting fact source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `name` | String | always | - | Saved print-design name. |
| `paperW` | Double | always | - | Paper width used by the print engine. |
| `paperH` | Double | always | - | Paper height used by the print engine. |
| `printerDPI` | Int32 | always | - | Printer resolution in dots per inch. |
| `countInRow` | Int32 | always | - | Number of labels/items printed per row. |
| `columnSpace` | Double | always | - | Horizontal space between columns. |
| `rowSpace` | Double | always | - | Vertical space between rows. |
| `printType` | String | always | PagePrintType.name | Target document/layout family. |
| `defaultTitleFontName` | String | always | - | Default title font family. |
| `defaultTitleFontSize` | Int32 | always | - | Default title font size. |
| `defaultTitleFontColor` | Int32 | always | - | Encoded default title color. |
| `defaultTextFontName` | String | always | - | Default body font family. |
| `defaultTextFontSize` | Int32 | always | - | Default body font size. |
| `defaultTextFontColor` | Int32 | always | - | Encoded default body color. |
| `actualTopSize` | Double | nullable | - | Measured/actual top area size. |
| `actualDownSize` | Double | nullable | - | Measured/actual bottom area size. |
| `tableDesignModeHeight` | Double | nullable | - | Table height used by design mode. |
| `price1` | String | nullable | good dynamic field id | First price attribute used for price-difference calculation. |
| `price2` | String | nullable | good dynamic field id | Second price attribute used for price-difference calculation. |
| `leftRightMargin` | Int32 | nullable | - | Horizontal page margin. |
| `upDownMargin` | Int32 | nullable | - | Vertical page margin. |
| `table` | Object | nullable | embedded | Table-layout configuration. |
| `fieldFields` | Array<Object> | nullable | embedded | Business/model fields placed on the design. |
| `textFields` | Array<Object> | nullable | embedded | Static text elements. |
| `imageFields` | Array<Object> | nullable | embedded | Image/logo/barcode-information elements. |
| `lineFields` | Array<Object> | nullable | embedded | Line elements. |
| `rectangleFields` | Array<Object> | nullable | embedded | Rectangle elements. |
| `atbFields` | Array<Object> | nullable | embedded | Dynamic product-attribute elements. |
| `differencePricePercentage` | Object | nullable | embedded | Element displaying calculated price difference percentage. |

## Runtime, request-only, or calculated fields

These names may appear in Dart models or API responses, but are not reliable stored fields of this collection.

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `priceAtb1Name` | String | runtime | goodGroup.atb.name | Display name resolved for `price1`. |
| `priceAtb2Name` | String | runtime | goodGroup.atb.name | Display name resolved for `price2`. |
| `fieldFields[].title` | String | runtime | dictionary/UI | Printed label resolved by the client; the current embedded serializer does not store it. |
| `fieldFields[].value` | String | runtime | source record | Value supplied to the print renderer. |
| `lock, childSizeHeight, imageProvider, imageFile` | various | UI/runtime | - | Designer/rendering state not serialized into MongoDB. |

## Embedded structure: `fieldFields[] / DesignPrintFieldFieldsModel`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `fieldName` | String | always | InvoiceFields/PartnerFields.name | Business field rendered by this element. |
| `positionX` | Double | always | - | Horizontal position. |
| `positionY` | Double | always | - | Vertical position. |
| `rotation` | Double | always | - | Rotation angle. |
| `titleFontName` | String | always | - | Title font family. |
| `titleFontSize` | Int32 | always | - | Title font size. |
| `titleFontColor` | Int32 | always | - | Encoded title color. |
| `textFontName` | String | always | - | Value font family. |
| `textFontSize` | Int32 | always | - | Value font size. |
| `textFontWeight` | Int32 | always | - | Value font weight. |
| `textFontColor` | Int32 | always | - | Encoded value color. |
| `textBackColor` | Int32 | always | - | Encoded value background color. |
| `isBarcode` | Boolean | always | - | Render value as a barcode. |
| `barcodeType` | String | always | print barcode type | Barcode symbology name. |
| `barcodeHeight` | Int32 | nullable | - | Barcode height. |
| `barcodeWidth` | Int32 | nullable | - | Barcode width. |
| `showBarcodeText` | Boolean | always | - | Show human-readable barcode text. |
| `barcodeTextFontSize` | Int32 | always | - | Barcode caption font size. |
| `removeTitle` | Boolean | always | - | Suppress the title. |
| `valueType` | String | always | print value type | Formatting/value interpretation name. |

## Embedded structure: `textFields[] / atbFields[] / differencePricePercentage`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `positionX` | Double | always | - | Horizontal position. |
| `positionY` | Double | always | - | Vertical position. |
| `rotation` | Double | always | - | Rotation angle. |
| `fontName` | String | always | - | Font family. |
| `fontSize` | Int32 | always | - | Font size. |
| `fontWeight` | Int32 | always | - | Font weight. |
| `fontColor` | Int32 | always | - | Encoded text color. |
| `backColor` | Int32 | always | - | Encoded background color. |
| `atbId` | String | attribute elements | goodGroup.atb[].id | Exact dynamic attribute id; used for attribute elements. |
| `text` | String | always | - | Static text or configured content. |
| `isBarcode` | Boolean | always | - | Render value as barcode. |
| `barcodeType` | String | nullable | print barcode type | Barcode symbology name. |
| `barcodeHeight` | Int32 | nullable | - | Barcode height. |
| `barcodeWidth` | Int32 | nullable | - | Barcode width. |
| `showBarcodeText` | Boolean | nullable | - | Show barcode caption. |
| `barcodeTextFontSize` | Int32 | always | - | Barcode caption font size. |
| `valueType` | String | always | print value type | Value formatting name. |

## Embedded structure: `imageFields[] / DesignPrintImageFieldsModel`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `positionX` | Double | always | - | Horizontal position. |
| `positionY` | Double | always | - | Vertical position. |
| `rotation` | Double | always | - | Rotation angle. |
| `width` | Double | always | - | Rendered width. |
| `height` | Double | always | - | Rendered height. |
| `isStoreLogo` | Boolean | always | salesroomInfo.image | Use the store logo. |
| `isStoreBarcodeInfo` | Boolean | always | salesroomInfo.barcodeInfo | Use store barcode information. |
| `image` | String/bytes | nullable | - | Serialized custom image content. |

## Embedded structure: `lineFields[] / DesignPrintLineFieldsModel`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `positionX` | Double | always | - | Horizontal position. |
| `positionY` | Double | always | - | Vertical position. |
| `thickness` | Int32 | always | - | Line thickness. |
| `color` | Int32 | always | - | Encoded line color. |
| `horizontal` | Boolean | always | - | Horizontal versus vertical orientation. |

## Embedded structure: `rectangleFields[] / DesignPrintRectangleFieldsModel`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `positionX` | Double | always | - | Horizontal position. |
| `positionY` | Double | always | - | Vertical position. |
| `thickness` | Int32 | always | - | Border thickness. |
| `color` | Int32 | always | - | Encoded border color. |
| `width` | Int32 | always | - | Rectangle width. |
| `height` | Int32 | always | - | Rectangle height. |
| `radius` | Int32 | always | - | Corner radius. |

## Embedded structure: `table / DesignPrintTableFieldsModel`

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `positionY` | Double | always | - | Vertical table position. |
| `rowOn, goodsCodeOn, goodsNameOn, countOn, unitPriceOn, priceAtb1On, priceAtb2On, discountOn, totalPriceOn, taxOn` | Boolean fields | always | - | Column/row visibility flags. |
| `rowFlex, goodsCodeFlex, goodsNameFlex, countFlex, unitPriceFlex, priceAtb1Flex, priceAtb2Flex, discountFlex, totalPriceFlex, taxFlex` | Number fields | always | - | Relative column widths. |
| `priceAtb1ID, priceAtb2ID` | String | nullable | good dynamic field id | Exact dynamic price attribute ids. |
| `showPriceAtb1And2InOneColumn` | Boolean | always | - | Combine both price attributes in one column. |
| `showPercentageDifferenceInRow` | Boolean | always | - | Show price percentage difference in each row. |
| `goodsNameFontName, titleFontName, rowFontName` | String fields | always | - | Font family settings. |
| `goodsNameFontSize, goodsNameFontWeight, titleFontSize, titleFontWeight, rowFontSize, rowFontWeight` | Int32 fields | always | - | Font size/weight settings. |
| `titleFontColor, titleBackColor, rowFontColor, rowBackColor` | Int32 fields | always | - | Encoded text/background colors. |
| `borderThickness` | Double | always | - | Table border thickness. |
| `goodNameInRow` | Boolean | always | - | Render product name as its own row. |
| `titleHeight` | Double | always | - | Header-row height. |
| `rowHeight` | Double | always | - | Data-row height. |

## Important reporting rules

- Nested layout objects are documented because they are stored inside the same MongoDB document.
- `valueType` defaults to `s` for string/default formatting; source comments define `n` number, `m` money, and `d` date/time.
- Do not interpret color integers, coordinates, or font weights as business measures.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
