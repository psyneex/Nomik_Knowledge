# Smart Report executable API contract

This file defines the exact **inner executor request** accepted by the Nomik Smart Report API. It is not a Qwen response. The deterministic report compiler produces `query` and optional `detailQuery`; the orchestrator submits each one separately using this contract.

## Endpoint and database context

- Endpoint: `POST /SmartReport/execute`.
- The selected account-year database is supplied by the caller in the existing `dbName` HTTP header.
- `dbName` must never appear in `collection`, the pipeline, or a database command.
- The endpoint executes one read-only MongoDB aggregation and returns its rows as a raw JSON array.

## Exact executor request

`POST /SmartReport/execute` accepts exactly one compiler-generated query object. Do not send `ReportIntent`, `presentation`, `status`, `question`, prose, comments, or any other top-level field to this endpoint.

```json
{
  "collection": "saleHeader",
  "pipeline": [
    {
      "$match": {
        "regDate": {
          "$gte": {"$date": "2026-01-01T00:00:00.000Z"},
          "$lt": {"$date": "2026-02-01T00:00:00.000Z"}
        },
        "customerID": {"$oid": "67e4f9f8debd87f09c001619"}
      }
    },
    {
      "$group": {
        "_id": "$customerID",
        "totalPayable": {"$sum": "$payable"}
      }
    }
  ],
  "options": {
    "allowDiskUse": true,
    "maxRows": 5000,
    "maxTimeMS": 60000
  }
}
```

Only these top-level keys are accepted:

| Key | Required | Type | Rule |
|---|---:|---|---|
| `collection` | yes | String | Exact physical starting collection name; case-sensitive. |
| `pipeline` | yes | Array of objects | MongoDB aggregation stages. Each top-level stage object must contain exactly one key beginning with `$`. |
| `options` | no | Object | Only `allowDiskUse`, `maxRows`, and `maxTimeMS` are accepted. |

An empty pipeline is technically valid but should be emitted only when a deliberately unfiltered, row-limited read is actually requested. Never omit `pipeline`.

## Options and hard limits

| Option | Default | Accepted range/type | Guidance |
|---|---:|---|---|
| `allowDiskUse` | `true` | Boolean | Keep `true` for analytical grouping/sorting, but never treat it as a substitute for early filtering. |
| `maxRows` | `5000` | Integer `1..20000` | Choose the smallest value sufficient for the requested report. |
| `maxTimeMS` | `60000` | Integer `1..180000` | Keep the default unless the report is known to need more time. |

The API also enforces at most 100 model-supplied stages, a 1 MB request body, and a 20 MB encoded response. It appends a final safety limit of `maxRows + 1` to detect truncation. If the report itself means "top N," still emit the semantic `$sort` followed by `$limit`; do not rely on the API's final safety limit for business meaning.

## BSON values: use MongoDB Extended JSON

JSON strings are not BSON ObjectIds or BSON Dates. Use Extended JSON inside the pipeline:

```json
{
  "_id": {"$oid": "67e4f9f8debd87f09c001619"},
  "regDate": {"$gte": {"$date": "2026-01-01T00:00:00.000Z"}}
}
```

- Use `{"$oid":"...24 hex characters..."}` for every field documented as `ObjectId`.
- Use `{"$date":"...UTC ISO-8601..."}` for BSON dates and preserve half-open ranges (`$gte` start, `$lt` end-exclusive).
- Keep normal numeric report values as JSON numbers. Extended forms such as `$numberLong` or `$numberDecimal` may be used only when their BSON distinction is required.
- Never serialize an ObjectId as a plain string or a date as a display-formatted Persian/local string.

## Collection validation

- `collection` and every collection named by `$lookup.from`, `$graphLookup.from`, or `$unionWith` must be one of the exact fixed names in `mcn_collection_names.md`, or a valid dynamic warehouse collection.
- A dynamic warehouse collection must be exactly `ware_docs_<24-character warehouse ObjectId>`. The API verifies that the corresponding warehouse document exists in the selected database.
- There is no generic `ware_docs` collection and no separate `user` collection.
- Never generate a collection name from free text, a translated label, or an unverified id.

## Read-only and operator restrictions

The endpoint rejects the following operators anywhere in the request. Do not emit them, including inside nested lookup/union pipelines.

### Write stages

- `$out`
- `$merge`

### Operational, diagnostic, or unbounded stages

- `$changeStream`
- `$changeStreamSplitLargeEvent`
- `$collStats`
- `$currentOp`
- `$indexStats`
- `$listLocalSessions`
- `$listSearchIndexes`
- `$listSessions`
- `$planCacheStats`
- `$querySettings`
- `$queryStats`

### Server-side code or unsafe dynamic field access

- `$accumulator`
- `$function`
- `$where`
- `$code`
- `$scope`
- `$getField`
- `$setField`
- `$objectToArray`
- `$arrayToObject`

For current Nomik dynamic product keys containing `|`, use the exact field path directly, for example `"atb|1001"` as a match/project key or `"$atb|1001"` as an aggregation expression. If a future field cannot be accessed without a blocked dynamic-field operator, treat that report as unsupported and request clarification; do not work around the validator.

## Credential exclusions

Never reference, project, rename, calculate from, or return:

- `userGroup.users.userPass`
- `saleSettings.passwordForRemoveItemFromInvoice`

The API rejects explicit credential-field references and recursively removes those field names from results as a second safety layer. The deterministic compiler must omit them by design; Qwen cannot emit fields.

## Performance requirements that affect the payload

1. Internally determine result grain, active/voided scope, native filter locations, and the most selective starting collection.
2. Put the selective native `$match` first whenever semantics allow it.
3. Use only necessary `$lookup`, `$graphLookup`, and `$unionWith` stages.
4. Match and narrowly project inside lookup pipelines.
5. Reduce/group rows before decorative name lookups when semantics allow it.
6. Project only fields needed by later stages or the requested raw result.
7. Never add an unrequested `finalized` filter. Use `true` or `false` only when explicitly requested.

The internal plan must influence `collection` and `pipeline`, but it must not appear as extra text or extra JSON fields in the executable request.

## API response contract

- Success: HTTP 200; body is the raw result array in relaxed MongoDB Extended JSON.
- `x-smart-report-row-count`: number of returned rows.
- `x-smart-report-truncated`: `true` when the API removed the extra detection row because `maxRows` was reached.
- Invalid model payload: the existing Nomik HTTP 203 convention with `message = customMessage`.
- Database/runtime failure: HTTP 203 with `message = serverException`.

The executor returns data, not presentation metadata. The orchestration/application layer associates this raw response with the validated presentation specification. Do not invent `{success, data}` or `MethodsReturn` around a successful executor request.

## Inner query checklist

Before the orchestrator sends a compiler-generated query to the executor, verify all of the following:

1. The inner query is one parseable JSON object.
2. Its top-level keys are only `collection`, `pipeline`, and optional `options`.
3. `collection` is the chosen selective start, not merely the report's display subject.
4. Every stage object has exactly one stage operator.
5. ObjectIds and dates use Extended JSON.
6. All referenced collections are exact and documented.
7. No blocked operator or credential field appears at any nesting level.
8. Active/voided, date-field, and finalized semantics match the user's words.
9. `$match` and reduction happen before avoidable enrichment.
10. Output aliases exactly match the presentation fields that consume this query.
11. Options stay within hard limits and `maxRows` is no larger than necessary.
