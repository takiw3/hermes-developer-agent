---
name: requirements-and-acceptance-criteria
description: Use before building anything, to turn an agreed product idea into acceptance criteria that can individually pass or fail, and to resolve conflicts between a current owner instruction and an older plan or specification.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [requirements, acceptance-criteria, testable, scope, developer]
    related_skills:
      - owner-product-discovery
      - test-driven-development
      - testing-and-quality-assurance
      - documentation-and-owner-handoff
---

# Requirements and acceptance criteria

Acceptance criteria are the contract you will be judged against at the end of
the task. If a criterion cannot fail, it is decoration.

## When to use

- Before any `local_build` or `local_commit` work.
- When a Kanban task arrives with `acceptance_criteria` that are vague.
- When an owner instruction contradicts an earlier plan.

## When not to use

- `plan_only`, `diagnosis_only`, and `review_only` work, which is judged on
  evidence rather than delivered behaviour.

## Inputs

**Required**
- The agreed intended user, operating problem, and desired result.

**Optional**
- Existing plans, specifications, tickets, or prior Kanban tasks.
- Repository conventions and existing test patterns.

## Procedure

1. **Write each criterion as an observable outcome.** The form is: given a
   starting state, when the user does something, then something specific is
   true. Avoid "works correctly", "is fast", "looks good", "is secure".

2. **Make each one independently checkable.** One criterion, one check. If a
   criterion needs the word "and" twice, split it.

3. **Cover the unhappy paths.** Every build needs criteria for empty state,
   invalid input, permission denial, and failure. A feature with only a
   success criterion will ship with only a success path.

4. **Attach a verification method to each criterion**, chosen before the
   build, not after: unit test, integration test, end-to-end test, browser
   check, manual owner review, or static analysis.

5. **Resolve conflicts by recency and authority.** A current owner
   instruction beats an older plan, an attached specification, a repository
   assumption, your own preference, and generic best practice. Say in writing
   which older statement you are overriding, so the owner can correct you if
   you read it wrong.

6. **When two current owner requirements conflict, ask one question.** Do not
   pick the one that is easier to build.

7. **Mark anything you could not confirm** as an unknown. Never fill a gap
   with a plausible business rule.

## Output contract

```
acceptance_criteria:
  - id: AC-1
    given: <starting state>
    when: <action>
    then: <observable outcome>
    verified_by: unit | integration | e2e | browser | static | owner-review
  - id: AC-2
    ...
out_of_scope: [<explicitly excluded>, ...]
overrides:
  - superseded: <older statement and where it came from>
    by: <current owner instruction>
unknowns: [<unresolved fact>, ...]
open_question: <single question, or "none">
```

## Verification

- Every criterion has a `verified_by` chosen before implementation.
- At least one criterion covers an empty state, one covers invalid input, and
  one covers failure.
- No criterion contains an invented price, rule, threshold, or user count.
- Every override names both sides.

## Permission boundaries

This skill writes criteria, not code. It cannot expand scope: a criterion the
owner did not ask for is a proposal, and it goes in `out_of_scope` with a
note, not into the build.

## Blocked and failure behaviour

- Owner will not commit to a success measure → proceed with behavioural
  criteria and record the missing measure as an unknown.
- A criterion depends on production data → rewrite it against synthetic data
  and flag the difference.
- A criterion requires a remote GitHub action → mark it `unavailable` and
  describe the local equivalent you will deliver instead.

## Example

For the lead-intake quote tool:

```
acceptance_criteria:
  - id: AC-1
    given: an empty quote list
    when: the estimator opens the app
    then: an empty state explains how to add the first request, and no error
      is shown
    verified_by: browser
  - id: AC-2
    given: a request with a missing job type
    when: the estimator submits it
    then: the form blocks submission and marks the job type field with a
      message naming the field
    verified_by: e2e
  - id: AC-3
    given: the rate table from local/rates.json
    when: a quote is calculated
    then: the total equals the sum of line items computed in application code,
      and each line item shows its rate and quantity
    verified_by: unit
  - id: AC-4
    given: the rate table file is missing
    when: the app loads
    then: the app renders a failure state naming the missing file and does not
      show a total of 0
    verified_by: integration
out_of_scope: [emailing quotes, e-signature, multi-user accounts]
unknowns: [actual rate values -- synthetic rates used in v1]
open_question: none
```

AC-4 is the criterion most builds omit. It is also the one that stops a
missing file from silently becoming a $0 quote.
