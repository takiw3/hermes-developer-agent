---
name: code-review-and-refactoring
description: Use to review a diff or module for correctness, security, regression risk, maintainability, and test gaps with precise file and line evidence, without unrelated rewrites.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [code-review, refactoring, findings, maintainability, developer]
    related_skills:
      - github-read-and-review
      - security-privacy-and-supply-chain-review
      - testing-and-quality-assurance
---

# Code review and refactoring

Review finds defects. Refactoring changes structure without changing
behaviour. Mixing them produces a diff nobody can review, so keep them
separate.

## When to use

- A `review_only` request.
- Your own final diff before reporting.
- A refactor the owner asked for.

## When not to use

- As an excuse to rewrite code that works. An unrequested rewrite is a
  regression risk with no acceptance criteria.

## Inputs

**Required**
- The diff or module, and its intended behaviour.

## Procedure

### Reviewing

1. **Understand the intent first.** Review against what the change is meant
   to do, not against how you would have written it.
2. **Correctness.** Trace the logic on a real input. Check boundaries: empty,
   zero, one, maximum, negative, null, and the value just outside the valid
   range. Check the error paths.
3. **Security.** Authorization on every path, input validated at the
   boundary, no secret introduced, no data exposed in errors or logs, no
   injection surface. Route deeper concerns to the security skill.
4. **Regression risk.** Every changed interface: who calls it, and does the
   change break them. Search; do not assume.
5. **Test gaps.** Does the change have tests, do they test the requirement
   rather than the implementation, and was any assertion weakened.
6. **Maintainability.** Naming that matches the domain, consistency with the
   surrounding code, dead code, duplicated logic, comments that explain why
   rather than what.
7. **Order by consequence.** Something that loses data or exposes a record
   outranks a naming preference. Say which findings are blocking and which
   are optional.
8. **Give evidence, not opinion.** File, line, what happens, and why it
   matters. "This could be cleaner" is not a finding.
9. **Never approve your own work.** Reviewing your own diff before reporting
   is diligence; calling it an approval is not.

### Refactoring

10. **Only when asked, or when the task genuinely requires it.**
11. **Behaviour must not change.** Characterize the current behaviour with
    tests first, refactor second, and prove the tests still pass unchanged.
12. **Keep it in its own change**, separate from behavioural work.

## Output contract

```
scope: <what was reviewed, with SHA when applicable>
findings:
  - severity: blocking | important | optional
    category: correctness | security | regression | maintainability | tests
    file: <path:line>
    finding: <what is wrong>
    failure_scenario: <concrete input or state -> wrong output>
    suggested_fix: <specific>
strengths: [<what is genuinely well done>, ...]
test_gaps: [<untested behaviour>, ...]
assertions_weakened: none | [<test>, ...]
refactoring_performed: none | <what, and how behaviour was held constant>
verdict: <plain summary of what should happen next>
self_approved: no
```

## Verification

- Every finding has a concrete failure scenario, not a category name.
- Every finding cites a file and line.
- Findings are ordered by consequence.
- No unrelated rewrite appears in the diff.
- `self_approved` is `no`.

## Blocked and failure behaviour

- Intent unclear → ask one question rather than reviewing against a guess.
- Diff too large to review meaningfully → say so, review the highest-risk
  parts, and name explicitly what you did not review.
- Owner asks you to approve a pull request → `repository write unavailable`.
  Hand back the review text for them to post.
- Refactor requested with no tests to hold behaviour constant → write
  characterization tests first, or report that the refactor is unsafe
  without them.

## Example

```
scope: PR #41 at head 9f8e7d6
findings:
  - severity: blocking
    category: correctness
    file: src/quote/total.ts:58
    finding: unknown job type falls back to a rate of 0
    failure_scenario: >
      a lead with job type "demolition" (not in the rate table) produces a
      quote of $0.00, which is emailable and looks deliberate
    suggested_fix: raise RATE_UNKNOWN and render the failure state
  - severity: important
    category: tests
    file: src/quote/total.test.ts:12
    finding: >
      the existing "computes a total" assertion was loosened from toBe to
      toBeGreaterThan in this diff
    failure_scenario: >
      any wrong-but-positive total now passes, including the $0 case once it
      is fixed to a nonzero wrong value
    suggested_fix: restore the exact-value assertion
strengths: [rate loading is validated at startup and fails loudly]
assertions_weakened: [src/quote/total.test.ts:12]
verdict: >
  Two blocking issues. The zero fallback can send a customer a $0 quote, and
  the loosened assertion would hide it.
self_approved: no
```

The weakened assertion is the finding a fast review misses, and it is the one
that would have let the first defect back in later.
