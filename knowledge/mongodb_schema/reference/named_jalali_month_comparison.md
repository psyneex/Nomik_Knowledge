# Explicit named Jalali month comparison

Use this planning rule only when the user names two Jalali months explicitly,
for example `مقایسه فروش تیر ماه با خرداد ۱۴۰۵`.

Do not use this two-month comparison rule when the months are connected with
`تا`/`through`, such as `دی ۱۴۰۴ تا تیر ۱۴۰۵`. That wording is one inclusive,
continuous month range and must include every intervening Jalali month according
to `named_jalali_month_range.md`.

- Each named month means its complete Jalali calendar month in Tehran time. It
  is not the current month-to-date and it is not an automatically aligned
  current/previous comparison.
- The application resolves any stated Persian year and grounds both complete
  UTC half-open ranges before the model plans the query.
- The selected store/account-year database remains dynamic. It is supplied to
  the executor as the `dbName` request header and must never appear in the
  Qwen Intent, collection name, or pipeline.
- At sale-header grain, final/net sales is `saleHeader.payable` and its stored
  date is `saleHeader.regDate`.

For a compact two-row sales comparison, use exactly this grounded shape. Every
uppercase token must already have been replaced by application grounding:

```text
collection: saleHeader
pipeline:
  $match: {$or: [
    {regDate: {$gte: CURRENT_START, $lt: CURRENT_END}},
    {regDate: {$gte: PREVIOUS_START, $lt: PREVIOUS_END}}
  ]}
  $group:
    _id: {$cond: [
      {$and: [{$gte: ["$regDate", CURRENT_START]}, {$lt: ["$regDate", CURRENT_END]}]},
      PERIOD_A_LABEL,
      PERIOD_B_LABEL
    ]}
    totalSales: {$sum: "$payable"}
  $project: {_id: 0, period: "$_id", totalSales: 1}
```

Return `detailQuery=null` and a non-required bar chart with `categoryField=period`
and one `totalSales` currency series. Never use `date`, `current`, `previous`,
`charts`, `kpis`, or a preselected database name.
