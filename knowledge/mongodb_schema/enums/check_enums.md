# Cheque/check enums

**Source:** `nomik_models/lib/models/accounting/get_pay_check_model.dart`.

## `GetPayCheckType`

Stored in `getCheck.type` / `payCheck.type` as the exact enum-name string.

| Stored string | Meaning |
|---|---|
| `getCheck` | Received/customer cheque. Physical collection: `getCheck`. |
| `payCheck` | Issued/company cheque. Physical collection: `payCheck`. |

## `GetPayCheckSituation`

Stored in `situation` as the declared integer.

| Value | Exact enum name | Meaning |
|---:|---|---|
| 1 | `awaitingDueDate` | Awaiting due date/presentation. |
| 2 | `cleared` | Cleared. |
| 3 | `bounced` | Bounced/returned unpaid. |
| 4 | `awaitingReissue` | Awaiting reissue. |
| 5 | `assigned` | Assigned/transferred. |
| 6 | `returned` | Returned. |

## `GetPayCheckOperation`

Stored in `checkHistory.operation` as the declared integer.

| Value | Exact enum name | Meaning |
|---:|---|---|
| 1 | `issueCheck` | Issue a cheque. |
| 2 | `reissueCheck` | Reissue a cheque. |
| 3 | `issueCustomerCheck` | Issue/assign a customer cheque. |
| 4 | `returned` | Return operation. |
| 5 | `cleared` | Clear operation. |
| 6 | `receiptCheck` | Receive a cheque. |
| 7 | `returnCustomerCheck` | Return a customer cheque. |
| 8 | `returnIssuedCheck` | Return an issued cheque. |
| 9 | `bounced` | Bounce operation. |
| 10 | `edit` | Edit operation. |

`checkHistory.checkID` references a row in `getCheck` or `payCheck`. It is unrelated to the sale/purchase header `checkID`, which is an idempotency token.
