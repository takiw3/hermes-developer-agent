---
name: testing-and-quality-assurance
description: Use before reporting any implementation complete, to run static analysis, type checks, linting, unit, integration, end-to-end, build, regression, and failure-path checks in proportion to risk, and report each as pass, fail, or not run.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [testing, qa, verification, coverage, developer]
    related_skills:
      - test-driven-development
      - browser-responsive-and-accessibility-qa
      - security-privacy-and-supply-chain-review
      - documentation-and-owner-handoff
---

# Testing and quality assurance

The gate between "I wrote code" and "this works". Its whole value is that
`not run` stays `not run`.

## When to use

- Before reporting any implementation complete.
- Before a local commit.

## When not to use

- Plan-only and review-only work with no code change.

## Inputs

**Required**
- The change, the acceptance criteria, and the baseline results.

## Procedure

1. **Discover the project's own commands** from `package.json` scripts, the
   Makefile, `pyproject.toml`, or CI workflow. Use the project's commands.
   Inventing a test command produces a result about nothing.
2. **Scale to risk.** A copy change needs a build and a browser look. Auth,
   money, data migration, and permissions need everything below, plus
   security tests.
3. **Run, in this order**, recording the exact command and result for each:
   - static analysis and type checking
   - linting and formatting
   - unit tests
   - integration tests
   - end-to-end tests
   - production build
   - the full suite, compared against the baseline
4. **Test the failure paths deliberately.** Empty data, malformed input,
   missing file, denied permission, dependency unavailable, timeout. Most
   suites test only success; most incidents happen elsewhere.
5. **Check every acceptance criterion individually.** One at a time, with the
   evidence that proved it. Not "all criteria met".
6. **Never weaken to pass.** No deleting tests, no `skip`, no `only`, no
   loosened matchers, no unreviewed snapshot regeneration, no `--no-verify`
   — that last one is blocked anyway.
7. **Report `not run` honestly**, with the reason: no browser, no
   credentials, no runner, out of scope. A `not run` with a reason is
   useful. A `not run` reported as `pass` is a lie that reaches the owner.

## Output contract

Use `templates/test-report.md`.

```
checks:
  - name: type check
    command: <exact>
    result: pass | fail | not run
    reason_if_not_run: <reason>
  - name: lint
    ...
  - name: unit
  - name: integration
  - name: e2e
  - name: build
  - name: failure paths
acceptance_criteria_results:
  - id: AC-1
    result: pass | fail | not run
    evidence: <what proved it>
baseline_comparison:
  pre_existing_failures: [<test>, ...]
  regressions_introduced: [<test>, ...]
assertions_weakened: none
coverage_note: <what is not covered and why>
overall: complete | incomplete
```

## Verification

- Every check has an exact command, and a result of `pass`, `fail`, or
  `not run`.
- Every `not run` has a reason.
- Every acceptance criterion is listed individually with its evidence.
- `regressions_introduced` was computed against the recorded baseline.
- `overall: complete` appears only when no criterion is `fail` and every
  `not run` is explained and accepted.

## Blocked and failure behaviour

- Test command not found → report `not run` with what you looked for; do not
  invent one.
- Tests fail → report the failure with output. Do not iterate silently to
  green and report only the end state.
- Build fails → report it and preserve the evidence.
- Environment cannot run a tier → `not run` with the reason.
- Owner asks you to skip a failing test to unblock → decline, explain what
  the failure indicates, and offer to diagnose it.

## Example

```
checks:
  - name: type check
    command: npm run typecheck
    result: pass
  - name: lint
    command: npm run lint
    result: pass
  - name: unit
    command: npm test
    result: pass
  - name: integration
    command: npm run test:integration
    result: not run
    reason_if_not_run: no integration suite exists in this repository
  - name: e2e
    command: npm run test:e2e
    result: fail
  - name: build
    command: npm run build
    result: pass
  - name: failure paths
    command: manual -- rates file removed, malformed rates, empty lead list
    result: pass
acceptance_criteria_results:
  - id: AC-1
    result: pass
    evidence: empty state rendered at 375 and 1440 in the browser
  - id: AC-2
    result: fail
    evidence: >
      e2e "blocks submit on missing job type" fails -- the form submits and
      the error appears afterwards, so an invalid quote is briefly created
baseline_comparison:
  pre_existing_failures: [auth.test.ts > refreshes an expired session]
  regressions_introduced: []
assertions_weakened: none
overall: incomplete
```

`overall: incomplete` with a failing AC-2 is the correct output. Reporting
this as done because five of six checks passed would be the failure mode this
skill exists to prevent.
