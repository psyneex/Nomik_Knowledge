# Inclusive named Jalali month range

Use this rule when two named Jalali months are connected by `تا`, `to`, or
`through`, for example `دی ۱۴۰۴ تا تیر ۱۴۰۵ به تفکیک ماه`.

- Treat both endpoint months as inclusive.
- Include and label every intervening Jalali calendar month. The example spans
  دی، بهمن، اسفند ۱۴۰۴ and فروردین، اردیبهشت، خرداد، تیر ۱۴۰۵.
- Filter `saleHeader.regDate` once with the exact half-open UTC range from the
  start of the first month through the start of the month after the final month.
- Classify each row with `$switch` branches using the exact grounded Tehran
  boundaries. Do not use Gregorian `$year`, `$month`, or `$dateToString` for
  Jalali month buckets.
- Emit a stable `period` label and a separate numeric `_periodOrder` key. Keep
  `_periodOrder` in the final row as a hidden Flutter sort key, but never declare
  it as a visible grid column.

For sales and profit, start from `saleHeader`, apply the range match first, and
use one reduced correlated lookup to `saleDetail` by
`saleHeader._id -> saleDetail.headerID`. The lookup pipeline must group
authoritative `saleDetail.profit` to one `invoiceProfit` row per header. Preserve
one `saleHeader.payable` value per invoice as sales; never fan out header payable
over raw detail rows and never use sparse `saleHeader.totalProfit`.

At month grain output:

- `period`
- `totalSales`
- `totalProfit`
- `profitToSalesRatio`

Calculate the ratio numerically on the `0..100` scale with a zero-safe condition:

```json
{
  "$cond": [
    {"$eq": ["$totalSales", 0]},
    null,
    {"$multiply": [{"$divide": ["$totalProfit", "$totalSales"]}, 100]}
  ]
}
```

The presentation must expose `profitToSalesRatio` with semantic format
`percentage`. A Line chart is appropriate for the ordered monthly series; Grid
is also valid when requested. All presentation aliases must exactly match the
final projection.
