---
name: performance-and-reliability
description: Use when a system is slow or must stay up under load, to inspect rendering, bundle size, queries, caching, concurrency, timeouts, retries, resource use, recovery, and observability against measured evidence.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [performance, reliability, latency, caching, observability, developer]
    related_skills:
      - backend-api-and-data-development
      - systematic-debugging
      - technical-architecture
---

# Performance and reliability

Measure before changing. Most performance work fails because someone
optimized the part that was already fast.

## When to use

- Something is measurably slow, or the owner reports it feels slow.
- Before a system takes real load for the first time.
- Reliability work: retries, timeouts, recovery.

## When not to use

- Speculatively, on a system nobody has complained about and nobody has
  measured. That is a way to add risk and call it improvement.

## Inputs

**Required**
- The symptom, or the target.

**Optional**
- Expected volume, latency target, current measurements.

## Procedure

### Performance

1. **Define the target** in user terms: which interaction, at which
   percentile, under what conditions. "Faster" is not a target.
2. **Measure the current state** and record it. Without a baseline there is
   no way to know whether a change helped.
3. **Find where the time actually goes** with a profiler, timings, or query
   logs. Never optimize from intuition.
4. **Check the usual causes, in order of frequency:**
   - N+1 queries, and queries missing an index
   - work repeated per item that could be done once
   - payloads far larger than the interface uses
   - synchronous work that could be deferred
   - render churn from unstable references or missing memoization
   - bundle size: unused dependencies, missing code splitting, large assets
   - unbounded lists rendered in full
   - missing or wrongly scoped caching
5. **Change one thing, measure again**, and record both numbers.
6. **Add a regression guard** where the target matters: a budget, a query
   count assertion, or a timing test.

### Reliability

7. **Timeouts on every outbound call.** A call without a timeout is an
   outage waiting for its dependency to hang.
8. **Retries only on retryable errors**, with backoff and jitter and a
   maximum, and never on a non-idempotent action or an ambiguous result.
9. **Concurrency**: what happens when two operations race. Decide it.
10. **Resource limits**: memory, connections, file handles, and the size of
    anything unbounded.
11. **Degradation**: what the product does when a dependency is down. Partial
    function beats a blank page.
12. **Recovery**: restart behaviour, in-flight work, and idempotency of
    anything replayed.
13. **Observability**: the signals that would let someone diagnose this at
    3am — latency, error rate, saturation, and the specific failure counts
    that matter here.

## Output contract

```
target: <interaction, percentile, conditions>
baseline:
  measurement: <number and how measured>
bottleneck: <where the time goes, with evidence>
changes:
  - change: <what>
    before: <number>
    after: <number>
regression_guard: <budget, assertion, or "none added">
reliability:
  timeouts: [<call: timeout>, ...]
  retries: <policy>
  concurrency: [<scenario: handling>, ...]
  resource_limits: [<limit>, ...]
  degradation: [<dependency down: behaviour>, ...]
  recovery: <behaviour>
observability: [<signal>, ...]
not_measured: [<what was not measured and why>, ...]
```

## Verification

- Every change has a before and after number from the same measurement
  method.
- The bottleneck claim is supported by profiling evidence, not reasoning.
- Every outbound call has a timeout.
- `not_measured` is populated honestly.

## Blocked and failure behaviour

- No way to measure → say so and stop. Do not optimize blind.
- Load testing needs production → refuse. Test against a synthetic dataset
  shaped like production and state the difference.
- Change would improve latency at the cost of correctness → stop and report
  the tradeoff; that is the owner's decision.
- Improvement is unmeasurable in noise → report it as unproven and revert it
  rather than claiming a gain.

## Example

```
target: quote list renders in under 500ms at p95 with 5,000 quotes
baseline:
  measurement: 4.2s at p95, measured over 20 loads with a 5,000-row fixture
bottleneck: >
  src/routes/quotes.ts:19 loads every quote, then fetches line items per
  quote inside the render loop -- 5,001 queries per page load, confirmed in
  the query log
changes:
  - change: single join query, paginated to 50 rows
    before: 4.2s
    after: 180ms
  - change: virtualized the list
    before: 180ms
    after: 140ms
regression_guard: >
  integration test asserts the list endpoint issues at most 2 queries
  regardless of row count
not_measured: [concurrent user load -- no load testing environment available]
```

The regression guard is the part that lasts. An assertion on query count
catches the next N+1 the day it is introduced.
