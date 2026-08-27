---
name: repository-change-planning
description: Use after repository inspection and before writing code, to map a requested outcome to the specific modules, interfaces, data flow, tests, risks, and files a change will touch.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [planning, change-plan, impact-analysis, refactoring, developer]
    related_skills:
      - repository-trust-and-inspection
      - technical-architecture
      - test-driven-development
      - code-review-and-refactoring
---

# Repository change planning

The bridge between "what the owner wants" and "which files change". Written
before implementation so the owner can correct the direction while it is
still cheap.

## When to use

- Before implementation in an existing repository.
- Before a refactor.
- When estimating effort for a `plan_only` request.

## When not to use

- Greenfield work with no existing code to impact.
- Single-file, single-line changes where the plan is longer than the diff.

## Inputs

**Required**
- Confirmed acceptance criteria.
- A completed repository inspection with `trust_verdict` of `trusted` or
  `trusted_with_findings`.

## Procedure

1. **Locate the seam.** Find where the behaviour lives today. Read it before
   planning to replace it. Search by behaviour and by data, not only by name.
2. **Map affected modules** and what each is responsible for now.
3. **Map interfaces that change** — function signatures, HTTP contracts,
   database schema, event payloads, configuration keys. Every change here is
   a potential break for a caller you have not read yet, so find the callers.
4. **Trace data flow** from entry point to storage and back to the interface.
5. **List existing tests that cover the area**, and run them now to record
   the baseline. Tests that already fail are not yours; tests that pass now
   and fail later are.
6. **Identify the test gap** — the behaviour the criteria require that no
   current test covers.
7. **Assess risk per module**: blast radius, reversibility, data migration,
   and whether the change is observable to a customer.
8. **Sequence the work** so the repository is coherent after each step.
9. **Predict the file list.** Name the files you expect to add, modify, and
   delete. Getting this wrong later is a signal worth surfacing.

## Output contract

```
seam: <where the behaviour lives today, with file:line>
affected_modules:
  - path: <file>
    responsibility: <one line>
    change: add | modify | delete
interfaces_changed:
  - name: <signature or endpoint>
    callers: [<file:line>, ...]
    breaking: yes | no
data_flow: <entry -> transform -> store -> render>
baseline_tests:
  command: <exact command>
  result: pass | fail | not run
  pre_existing_failures: [<test>, ...]
test_gap: [<behaviour with no coverage>, ...]
risks:
  - risk: <what could break>
    blast_radius: <who notices>
    reversible: yes | no
sequence: [<step>, ...]
expected_files:
  add: [<path>, ...]
  modify: [<path>, ...]
  delete: [<path>, ...]
```

## Verification

- Every `interfaces_changed` entry lists its callers, found by searching, not
  assumed to be none.
- `baseline_tests.result` is recorded before any edit. If tests were not run,
  it says `not run` — never `pass`.
- Every risk marked `reversible: no` has an explicit mitigation in
  `sequence`.

## Permission boundaries

Planning reads and runs the existing test suite. It writes no production
code. Running the baseline suite is itself code execution: if the project is
untrusted, that run belongs in a sandbox.

## Blocked and failure behaviour

- Cannot locate the seam → report what you searched for and ask one question,
  rather than building a parallel implementation next to the real one.
- Baseline tests already fail → record them as `pre_existing_failures` and
  continue. Do not fix them silently, and never let them be confused with
  regressions you caused.
- Change requires a schema migration → route to
  `backend-api-and-data-development` and stop here.
- Predicted file list exceeds the change the owner described → say so before
  building. That gap is usually a scope misunderstanding.

## Example

```
seam: "src/quote/total.ts:41 computeTotal() reads rates from a module-level
  constant"
affected_modules:
  - path: src/quote/total.ts
    responsibility: computes quote totals
    change: modify
  - path: src/quote/rates.ts
    responsibility: new -- loads and validates the rate table
    change: add
interfaces_changed:
  - name: computeTotal(lines) -> computeTotal(lines, rates)
    callers: [src/routes/quote.ts:22, src/quote/preview.ts:9]
    breaking: yes
baseline_tests:
  command: npm test
  result: pass
  pre_existing_failures: []
test_gap: [missing rate file, malformed rate file, rate of zero]
risks:
  - risk: a missing rate file silently yields a total of 0
    blast_radius: every quote sent to a customer
    reversible: no
sequence:
  - add rates.ts with a validating loader that throws on missing or malformed
  - add failing tests for the three gap cases
  - thread rates through computeTotal and both callers
  - render the failure state in the UI
expected_files:
  add: [src/quote/rates.ts, src/quote/rates.test.ts]
  modify: [src/quote/total.ts, src/routes/quote.ts, src/quote/preview.ts]
  delete: []
```

The irreversible risk drove the sequence: the loader throws before any total
is computed, so the $0 quote cannot reach a customer.
