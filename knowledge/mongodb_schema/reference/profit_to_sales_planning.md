# Profit-to-sales ratio planning

## Previous Jalali month ratio

For a request such as «نسبت بین فروش و سود ماه گذشته», use active
`saleHeader` documents in the caller-selected database. The caller supplies
`dbName` dynamically to the executor; it is not part of Qwen's `ReportIntent`.

The deterministic compiler uses the exact full previous Jalali month UTC interval.
The first stage must match stored `saleHeader.regDate` with that exact half-open
`$gte/$lt` range. Never invent a generic `date` field.

Never use sparse `saleHeader.totalProfit`. After the date match, perform the one
unavoidable correlated lookup to `saleDetail` with `saleHeader._id ->
saleDetail.headerID`. The lookup pipeline must immediately group matching detail
rows to one `invoiceProfit: {$sum: "$profit"}` result. Do not materialize a full
`saleLines` array. At header grain, project `invoiceSales: "$payable"` and read
the single aggregated `invoiceProfit` with a zero-safe `$arrayElemAt`/`$ifNull`.
Then aggregate one row with `totalSales` as the sum of `invoiceSales` and
`totalProfit` as the sum of `invoiceProfit`. This preserves one copy of header
payable per invoice while using authoritative line profit.
Project `_id: 0`, both totals, and the exact alias `profitToSalesRatio`. The
ratio is a percentage:

```json
{
  "$cond": [
    {"$eq": ["$totalSales", 0]},
    null,
    {"$multiply": [{"$divide": ["$totalProfit", "$totalSales"]}, 100]}
  ]
}
```

The compiler returns `detailQuery: null` and a non-required primary Grid with three
columns in this order: `totalSales` as currency, `totalProfit` as currency, and
`profitToSalesRatio` as percentage. Use singular `grid`; never emit `charts`,
`kpis`, root-level `columns`, or `dataSource: "query"`.
