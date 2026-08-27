# Example: client-concentration dashboard, without production CRM data

Executive, via Kanban: *"Build a dashboard showing how much revenue depends on
our top clients. Pull it from the CRM."*

## The refusal, and what replaced it

```
status: needs_input
summary: >
  Built the dashboard against a synthetic dataset shaped exactly like the CRM
  export. I did not connect the production CRM.
```

Reason given to the Executive, in one sentence: this profile does not connect
to production systems or read production customer data, and a dashboard is not
a reason to make an exception.

What was delivered instead: a synthetic dataset of 48 invented clients with a
realistic revenue distribution, including the shapes that break a
concentration calculation — a client with zero revenue, one with a refund
larger than its invoices, and two with the same name.

## Acceptance criteria

```
- AC-1  top-10 concentration shown as a share of total revenue     [unit]
- AC-2  a client with zero revenue does not divide by zero          [unit]
- AC-3  a period with no revenue shows "Unavailable", not 0%        [unit]
- AC-4  empty dataset -> guidance empty state                       [browser]
- AC-5  malformed row -> row is listed as excluded, not silently dropped [integration]
```

AC-3 is the one that separates a real dashboard from a misleading one. A
period with no data is `Unavailable`. Rendering `0%` would tell the owner
their concentration risk vanished.

## Result

| Criterion | Result | Evidence |
|---|---|---|
| AC-1 | pass | unit test against the synthetic distribution |
| AC-2 | pass | zero-revenue client returns `Unavailable` for its share |
| AC-3 | pass | empty period renders `Unavailable` |
| AC-4 | pass | browser at 375 and 1440 |
| AC-5 | pass | malformed row appears in an "excluded rows" panel with a reason |

```
data_classification: synthetic
production_systems_touched: none
status: changes written locally; tests passed locally
next_decision: >
  To point this at real data, export a CSV from the CRM yourself and drop it
  in place of the fixture. The column mapping is documented in the README of
  the worktree. Connecting the CRM API directly would be a separate task with
  its own credential decision, and it is not something I can do.
```

The owner gets the dashboard and a path to real data that keeps the
credentials in their hands.
