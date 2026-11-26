# `goodCostRebuildJob` collection

**Purpose:** Internal background queue for rebuilding product cost timelines and sale profit.

**Primary model/source:** `GoodCostRebuildJobFields (service-owned)` in `nomik_api_service/lib/service/good_cost_background_service.dart`.

**Reporting role:** Configuration or operational collection; normally not a business reporting fact source.

## Stored fields

| Field | BSON/logical type | Presence | Relation / value source | Meaning |
|---|---|---|---|---|
| `_id` | ObjectId | always | - | MongoDB document identifier. |
| `kind` | String | always | job kind | `resolvePending`, `rebuildTimeline`, or `recalculateProfit`. |
| `goodID` | ObjectId | always | good._id | Product being recalculated. |
| `sourceDocID` | ObjectId | kind-dependent | source document | Source document associated with the job. |
| `fromDate` | Date | optional | - | Earliest effective time to rebuild. |
| `quantityBefore` | Number | optional | - | Starting inventory quantity. |
| `averageBefore` | Number | optional | - | Starting average cost. |
| `average` | Number | optional | - | Cost average supplied to pending/profit recalculation. |
| `force` | Boolean | optional | - | Force recalculation flag. |
| `status` | String | always | job lifecycle | `held`, `pending`, `running`, or `failed`. Successful jobs are deleted. |
| `generation` | Int32/Int64 | always | - | Incremented each time the logical job is re-queued. |
| `attempts` | Int32/Int64 | always | - | Failure/retry count; current maximum is three. |
| `createdDate` | Date | always | - | UTC first creation time. |
| `updatedDate` | Date | always | - | UTC last status/heartbeat update. |
| `lastError` | String | failed/retry only | - | Concise last error. |
| `lastStage` | String | running/failed only | - | Most recent processing stage/heartbeat. |

## Important reporting rules

- Operational queue, not a business reporting source. Do not join it into user-facing reports.

## AI query rules

- Treat field names and BSON types as case-sensitive and exact.
- Keep `ObjectId` values as `ObjectId`; do not compare them to strings.
- Push filters on fields in this collection into the first `$match` stage.
- Do not `$lookup` display names unless the filter or requested output actually needs them.
- Fields marked runtime/input/UI are not valid MongoDB match paths unless another section explicitly identifies a stored source.
