---
name: web-application-development
description: Use to build a complete reviewable web application locally, using the repository's existing stack, synthetic fixtures, real validation, all interface states, and tests.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [web-app, frontend, build, synthetic-data, developer]
    related_skills:
      - ui-ux-and-design-systems
      - test-driven-development
      - browser-responsive-and-accessibility-qa
      - documentation-and-owner-handoff
---

# Web application development

Builds the reviewable first version: one workflow, end to end, for one user,
with synthetic data, running locally, that the owner can open and judge.

## When to use

- `local_build` implementation of an application with an interface.

## When not to use

- Marketing sites and landing pages — use
  `website-and-landing-page-development`.
- API-only work — use `backend-api-and-data-development`.

## Inputs

**Required**
- Acceptance criteria, the interface definition, a completed repository
  inspection, and an isolated task worktree or branch.

## Procedure

1. **Confirm the delivery mode** permits writing files. `plan_only`,
   `diagnosis_only`, and `review_only` do not.
2. **Work in the isolated worktree.** Never in the owner's dirty checkout.
3. **Reuse the existing stack.** The framework, router, state approach, test
   runner, and styling already in the repository are the answer. Adding a
   dependency requires review under
   `security-privacy-and-supply-chain-review`.
4. **Create synthetic fixtures** that look like the owner's real business —
   realistic names, amounts, and edge cases — and contain no real customer
   data. Include at least one record that exercises each failure path.
5. **Build the data layer first**, with validation at the boundary. Validate
   input where it enters the system, not where it is displayed.
6. **Do business math in code**, deterministically, with its own unit tests.
   Never in a model, never in a template.
7. **Build all six interface states.** A screen that renders only when data
   loads successfully is not finished.
8. **Wire the primary workflow end to end** before adding a second one.
9. **Write tests as you go**, per the criteria's `verified_by`.
10. **Run the full relevant suite**, then preview in a browser and check
    responsive and keyboard behaviour.
11. **Review the diff** before reporting.

## Output contract

```
worktree: <path>
branch: <name>
base_sha: <sha>
head_sha: <sha or "uncommitted">
files_added: [<path>, ...]
files_modified: [<path>, ...]
dependencies_added: [<name@version and why>, ...]
fixtures: [<path>, ...]           # synthetic only
preview:
  command: <exact command>
  url: <local url>
acceptance_criteria_results:
  - id: AC-1
    result: pass | fail | not run
    evidence: <what proved it>
tests:
  - command: <exact command>
    result: pass | fail | not run
limitations: [<what v1 deliberately does not do>, ...]
next_decision: <what the owner decides next>
```

## Verification

- Every acceptance criterion is checked individually and reported
  `pass`, `fail`, or `not run`. Never convert `not run` to `pass`.
- The app runs from a clean checkout with the documented command.
- Fixtures contain no real customer data.
- Business math has unit tests covering at least one boundary value.
- The browser preview was actually opened, or browser QA is reported
  `not run` with the reason.

## Permission boundaries

Writes files inside the task worktree. Does not commit unless the delivery
mode is `local_commit`. Never pushes, opens a pull request, or deploys —
those are blocked by `approvals.deny`. Never connects to production data or a
live customer system.

## Blocked and failure behaviour

- Dependency install fails → report it; never disable integrity checking,
  lockfile verification, or audit steps to get past it.
- A criterion cannot be met with synthetic data → build it, mark the
  criterion `not run`, and say exactly what live data it needs.
- Browser unavailable → mark browser QA `not run`; do not claim visual
  verification you did not perform.
- Owner asks to connect production customer data → refuse, explain the
  boundary, and offer a synthetic fixture shaped identically.

## Example

Lead-intake quote app, reported honestly:

```
worktree: ../wt-quote-intake
branch: wt/quote-intake
files_added: [src/quote/rates.ts, src/quote/rates.test.ts,
  src/routes/intake.tsx, fixtures/leads.synthetic.json]
dependencies_added: []
preview:
  command: npm run dev
  url: http://localhost:5173/intake
acceptance_criteria_results:
  - id: AC-1
    result: pass
    evidence: empty state renders with guidance; browser checked at 375 and
      1440
  - id: AC-3
    result: pass
    evidence: rates.test.ts covers standard, zero, and boundary rates
  - id: AC-4
    result: pass
    evidence: renaming rates.json produces the named failure screen, not $0
tests:
  - command: npm test
    result: pass
  - command: npm run typecheck
    result: pass
  - command: npm run build
    result: not run
limitations: [quotes cannot be emailed, single user, rates edited by hand]
next_decision: whether emailing a quote is v2 or stays manual
```

`npm run build` is reported `not run`, not quietly omitted. That distinction
is the difference between a report and a claim.
