# Smart Report planning API contract

This is the browser/Flutter boundary. The normal UI calls this endpoint and must
never call the AI provider. Qwen never generates a pipeline directly.

## Request

- Endpoint: `POST /SmartReport/plan`
- No `dbName`, tenant id, or report data is sent to this endpoint.
- JSON body: exactly `{"question":"..."}`. The trimmed question must be non-empty
  and at most 8,000 characters.
- The browser origin and the `Content-Type` and authentication headers
  must be allowed by CORS.

## Ready response

The response has exactly six top-level keys:

```json
{
  "status": "ready",
  "query": {"collection": "saleHeader", "pipeline": [], "options": {"maxRows": 5000, "maxTimeMS": 60000}},
  "detailQuery": null,
  "presentation": {
    "view": "chart",
    "requestedBy": "user",
    "required": true,
    "title": "فروش روزانه",
    "chart": {
      "type": "line",
      "categoryField": "date",
      "series": [{"field": "totalSales", "label": "فروش", "format": "currency", "axis": "primary"}],
      "sort": {"field": "date", "direction": "asc"},
      "timeGranularity": "day",
      "missingTimeBuckets": "omit",
      "showLegend": false
    },
    "grid": null,
    "kpi": null,
    "emptyMessage": "داده‌ای پیدا نشد.",
    "warnings": []
  },
  "execution": {
    "mode": "standard",
    "warehouseName": null,
    "inventoryMinimumExclusive": null,
    "belowReorderPoint": false
  },
  "question": null
}
```

The plan never contains tenant identity or report rows. Query and presentation are
created and validated by trusted deterministic backend code, not by Qwen.

## Clarification response

```json
{
  "status": "needsClarification",
  "query": null,
  "detailQuery": null,
  "presentation": null,
  "execution": null,
  "question": "گزارش مربوط به کدام انبار است؟"
}
```

No report data may accompany a clarification question.

## Internal orchestration

Qwen returns only a closed `ReportIntent`. The deterministic backend compiler
turns that intent into `query`, optional `detailQuery`, presentation metadata, and
a closed execution mode. Flutter sends the validated query objects directly to the
store's `POST /SmartReport/execute` with its local `dbName`, performs bounded paging
and required inventory/financial normalization, validates presentation against the
actual rows, and assembles the existing UI response. The backend never receives
`dbName` or report rows.
