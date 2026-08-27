---
name: test-driven-development
description: Use when fixing a defect or adding well-specified behaviour, to write a test that fails for the right reason first, implement the smallest change that makes it pass, and prove no assertion was weakened.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [tdd, testing, regression, red-green, developer]
    related_skills:
      - testing-and-quality-assurance
      - issue-to-local-fix
      - systematic-debugging
---

# Test-driven development

The point is not ceremony. It is that a test written after the fix tends to
test the fix, while a test written before it tests the requirement.

## When to use

- Fixing a reproducible defect.
- Adding behaviour with a clear acceptance criterion.
- Any change to business math, validation, or permission logic.

## When not to use

- Exploratory work where the requirement is still moving.
- Pure visual and layout work — use browser QA instead.

## Inputs

**Required**
- The specific behaviour required, from an acceptance criterion or a
  reproduction.

## Procedure

1. **Find the existing test file and conventions.** Match the repository's
   runner, structure, naming, and fixture style. A test suite with two
   dialects is a suite nobody maintains.
2. **Record the baseline.** Run the suite before writing anything, and list
   pre-existing failures. This is what protects you later from being blamed
   for a failure that was already there.
3. **Write one test for the required behaviour**, naming the case in the test
   title.
4. **Run it and watch it fail.** Read the failure message. Confirm it fails
   for the intended reason — a test that fails because of a typo, a missing
   import, or a wrong path is not red, it is broken. Record the failure
   output.
5. **Implement the smallest change** that makes it pass. Do not fix adjacent
   things. Note them for later.
6. **Run it and watch it pass.**
7. **Run the whole relevant suite** and compare to the baseline.
8. **Check no assertion was weakened.** Review the diff of the test files
   specifically for: deleted tests, `skip`, `only`, `todo`, loosened
   matchers, snapshots regenerated without inspection, widened tolerances,
   and try/catch swallowing a failure. Weakening a test to make a build green
   is the single most damaging thing available in this workflow.
9. **Add boundary cases** once green: empty, zero, negative, maximum, and
   the value just outside the valid range.

## Output contract

```
behaviour: <what is required>
baseline:
  command: <exact>
  result: <n passed, n failed>
  pre_existing_failures: [<test>, ...]
red:
  test_path: <file>
  test_name: <name>
  failure_output: <the actual message>
  failed_for_intended_reason: yes
green:
  files_changed: [<path>, ...]
  result: <n passed, n failed>
assertions_weakened: none
skipped_or_only_added: none
boundary_cases_added: [<case>, ...]
regressions_vs_baseline: none
```

## Verification

- `red.failure_output` contains the real message, quoted.
- `assertions_weakened` and `skipped_or_only_added` are both `none`, verified
  by reading the test diff, not asserted from memory.
- The final result is compared to the baseline, failure for failure.

## Blocked and failure behaviour

- Test passes before the fix → the test is wrong. Rewrite it; do not proceed.
- Cannot make it fail for the right reason → the behaviour is not understood
  yet. Route to `systematic-debugging`.
- Making it pass would require weakening another test → stop and report the
  conflict. Two requirements are colliding, and that is the owner's to
  resolve.
- Test runner unavailable → report `not run`. Never claim a red-green cycle
  you did not execute.

## Example

```
behaviour: an unknown job type must raise RATE_UNKNOWN, never total to 0
baseline:
  command: npm test
  result: 11 passed, 1 failed
  pre_existing_failures: [auth.test.ts > refreshes an expired session]
red:
  test_path: src/quote/total.test.ts
  test_name: "throws RATE_UNKNOWN for an unrecognised job type"
  failure_output: "expected 'RATE_UNKNOWN' to be thrown, received 0"
  failed_for_intended_reason: yes
green:
  files_changed: [src/quote/total.ts]
  result: 14 passed, 1 failed
assertions_weakened: none
skipped_or_only_added: none
boundary_cases_added: [rate of 0 for a known type, negative quantity,
  empty line-item list]
regressions_vs_baseline: none
```

The `auth.test.ts` failure appears in the baseline and in the result, at the
same count. That is what makes "no regressions" a verifiable claim rather
than a hopeful one.
