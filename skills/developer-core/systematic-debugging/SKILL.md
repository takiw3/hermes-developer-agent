---
name: systematic-debugging
description: Use when a defect's cause is unknown, to reproduce it reliably, separate symptom from cause, capture evidence, test competing explanations, and stop at diagnosis unless the task asked for a fix.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [debugging, root-cause, reproduction, evidence, developer]
    related_skills:
      - issue-to-local-fix
      - ci-diagnosis
      - test-driven-development
---

# Systematic debugging

Guess-and-check debugging is how a one-line defect becomes a forty-line diff
that changed six things and fixed none of them. This is the alternative.

## When to use

- A defect whose cause is not obvious.
- Intermittent or environment-specific failures.
- A `diagnosis_only` request.

## When not to use

- When the cause is already known and the task is the fix.

## Inputs

**Required**
- The symptom: what was expected, what happened, and where.

## Procedure

1. **State the symptom precisely.** Expected, actual, where, and how often.
   "It's broken" is not a symptom.
2. **Reproduce it reliably** before theorizing. If you cannot reproduce it,
   the immediate job is to find conditions that do, not to guess at causes.
3. **Record the exact reproduction**: environment, versions, input, steps,
   and observed output.
4. **Bisect the space, do not wander it.** Narrow by layer (interface,
   transport, application, storage), by time (`git bisect` against a known
   good commit), by input (minimize the failing case), and by environment
   (does it fail in a clean checkout).
5. **Separate symptom from cause.** The place it surfaces is usually not the
   place it originates. Trace the bad value backwards to where it became bad.
6. **Write down competing explanations** — at least two — and the observation
   that would distinguish them. One hypothesis is not debugging.
7. **Test one at a time**, changing exactly one variable, and record what
   each observation eliminated.
8. **Capture evidence**: logs, stack traces, query output, timings, network
   traces, screenshots. A cause without evidence is a guess in a suit.
9. **Confirm the cause by control.** You should be able to turn the defect on
   and off. If you cannot, you have a correlation.
10. **Stop at diagnosis if the request was diagnosis.** Do not implement a
    fix nobody asked for.
11. **Revert every temporary probe.** Debug logging, hardcoded values, and
    disabled code left behind become tomorrow's defect.

## Output contract

```
symptom:
  expected: <what should happen>
  actual: <what happens>
  frequency: always | intermittent | conditional
reproduction:
  reproduced: yes | no
  environment: <versions and platform>
  steps: [<step>, ...]
  minimal_case: <smallest input that fails>
hypotheses:
  - hypothesis: <explanation>
    distinguishing_observation: <what would prove or kill it>
    result: confirmed | eliminated | untested
root_cause:
  file: <path:line>
  mechanism: <why this produces the symptom>
  confirmed_by: <the control that turns it on and off>
evidence: [<log, trace, timing, screenshot>, ...]
contributing_factors: [<what let it reach production>, ...]
fix_implemented: yes | no   # no, unless the task asked for one
temporary_probes_removed: yes
recommended_fix: <if not implemented>
```

## Verification

- `root_cause.confirmed_by` describes an actual control, not a rationale.
- At least two hypotheses were considered and at least one was eliminated by
  observation.
- Every probe added during the session was removed.
- If not reproduced, `root_cause` is empty rather than speculative.

## Blocked and failure behaviour

- Cannot reproduce → report exactly what you tried and what varied, and ask
  the one question most likely to unlock it. Never state a cause you could
  not confirm.
- Only reproducible in production → stop. This profile has no production
  access. Report what would need to be captured, and hand it to the
  Executive.
- Cause is in a third-party dependency → report the version, the specific
  behaviour, and the upstream reference; do not patch a dependency in place.
- Multiple independent defects → separate them and report each; do not merge
  them into one narrative.

## Example

```
symptom:
  expected: quotes list shows all quotes for the estimator
  actual: quotes created before noon are missing
  frequency: conditional
reproduction:
  reproduced: yes
  minimal_case: one quote created at 09:00 local, one at 13:00 local
hypotheses:
  - hypothesis: the list query filters on a date range
    distinguishing_observation: inspect the generated SQL
    result: confirmed
  - hypothesis: pagination drops the first page
    distinguishing_observation: create only one early quote and reload
    result: eliminated -- the single early quote is still missing
root_cause:
  file: src/quote/list.ts:27
  mechanism: >
    created_at is stored in UTC but compared against a local-midnight
    boundary constructed with new Date().setHours(0,0,0,0). In UTC-4, local
    midnight is 04:00 UTC, so quotes created before ~08:00 local... in fact
    every quote whose UTC timestamp falls before the local-midnight boundary
    is excluded. The morning window is the visible consequence.
  confirmed_by: >
    setting TZ=UTC makes the defect disappear; setting TZ=America/Toronto
    reproduces it exactly
evidence: [generated SQL with the boundary literal, both TZ runs]
contributing_factors: [no test covers a non-UTC timezone]
fix_implemented: no
recommended_fix: >
  compare in UTC by converting the local day boundary with the estimator's
  timezone, and add a test that runs the list query under TZ=America/Toronto
```

The timezone control is what makes this a cause rather than a theory.
