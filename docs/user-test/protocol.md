# User-test protocol

> **Owner:** Chung Ngon Man (test and QA) · **Reviewer:** Li Mu Qiu (test and QA) · **Approved:** Tang Yi Jie, 13 Nov 2026


Purpose: produce a reproducible record of how long the six core tasks take and how often they succeed. The numbers in report §7 come from this record.

## Setup

1. `README.md` §Startup, Node 24: `npm run setup`, `npm run db:setup`, `RESET_DEMO_DATA=YES npm run db:seed:demo`, `npm run dev:local`.
2. Demo accounts (password `Demo1234!`): `customer.a@demo.com`, `staff@demo.com`, `driver@demo.com`, `admin@demo.com`.
3. One participant, one observer. The observer reads the task, starts the clock at the participant's first click, stops it at the last confirmation, and records the row. No help during a task; a stuck participant is recorded as `blocked` and the task is reset.

## Tasks

| # | Task | Starts as | Ends when |
|---|---|---|---|
| T1 | Create an order with two line items | customer.a | order number shown |
| T2 | Confirm, pick and ship that order | staff | status SHIPPED |
| T3 | Assign the driver, record pickup and delivery | staff, then driver | status DELIVERED |
| T4 | Cancel a CONFIRMED order and observe the stock return | customer.a | stock back to its pre-order value |
| T5 | Read the report for the current month | admin | aggregate visible |
| T6 | Export a selected date range as CSV | admin | file downloaded |

## Record

One row per attempt in `sessions.csv`:

```
participant,task,attempt,start_iso,end_iso,outcome,notes
```

`outcome` is `success`, `blocked` or `abandoned`. `notes` records the first wrong control the participant tried, if any.

## Analyse

```
node docs/user-test/summarise.mjs docs/user-test/sessions.csv
```

The script prints per-task success counts, the overall success rate and the median duration, and emits the markdown block for `logistics/evidence/user-validation.md`. Report the output as produced; do not edit rows after the session.
