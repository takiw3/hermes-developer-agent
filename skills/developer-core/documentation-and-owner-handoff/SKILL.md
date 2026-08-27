---
name: documentation-and-owner-handoff
description: Use at the end of every task to explain the result in business-owner language, covering what exists, how to run it, what was verified, what was not, the limitations, and the next decision.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [documentation, handoff, owner, communication, developer]
    related_skills:
      - testing-and-quality-assurance
      - cross-team-developer-handoffs
      - deployment-and-release-readiness
---

# Documentation and owner handoff

The last step of every task, and the one the owner actually reads. A perfect
build with an unreadable handoff is a build the owner cannot evaluate, which
means it may as well not exist.

## When to use

- At the end of every task, of every delivery mode.

## When not to use

- Never skipped. Even a blocked task gets a handoff explaining the block.

## Inputs

**Required**
- The work, the acceptance criteria results, and the test results.

## Procedure

1. **Lead with the outcome in the owner's terms.** What is now possible that
   was not possible before, for the person who has the problem. Not "added a
   validating rate loader" — "an unknown job type can no longer produce a $0
   quote."
2. **Say exactly where it is** and how to run it: the worktree, the branch,
   the exact command, and the URL.
3. **Report each acceptance criterion individually** as `pass`, `fail`, or
   `not run`, with the evidence. This is the section that makes the handoff
   trustworthy, so do not summarize it away.
4. **Separate what you verified from what you did not.** Anything `not run`
   gets its reason. Never imply coverage you do not have.
5. **State the limitations plainly**, including what v1 deliberately does not
   do. An owner who discovers a limitation themselves stops trusting the
   report.
6. **Name the next decision**, and make it theirs. Give impact, effort, and
   confidence so they can decide quickly.
7. **Ask whether it should go on Kanban** rather than creating work
   unilaterally.
8. **Write in plain language.** No jargon that only helps you. Name a file
   when it helps them act, not to sound thorough.
9. **Never include** a credential, a customer record, private source in a
   context that will travel, or any community or product promotion.

## Output contract

Use `templates/developer-result.yaml`.

```
outcome: <what the owner can now do, one or two sentences>
where:
  worktree: <path>
  branch: <name>
  run_command: <exact>
  url: <local url, if any>
acceptance_criteria_results:
  - id: AC-1
    result: pass | fail | not run
    evidence: <what proved it>
verified: [<check: result>, ...]
not_verified: [<check: reason>, ...]
limitations: [<plain-language limitation>, ...]
status: <exact status language from docs/testing-standard.md>
next_decision:
  decision: <what the owner decides>
  impact: <business terms>
  effort: <rough>
  confidence: high | medium | low
add_to_kanban: <question to the owner>
```

## Verification

- Every acceptance criterion appears individually.
- Every `not_verified` entry has a reason.
- The status line uses the exact vocabulary, and does not say deployed, live,
  merged, released, production-ready, or secure without the evidence those
  words require.
- The run command was actually run and works from a clean state.
- No credential, customer record, or promotion appears anywhere.

## Blocked and failure behaviour

- Task blocked → still produce a handoff: what was attempted, what blocked
  it, what you preserved, and the one question or decision needed.
- Criteria failed → report the failure first, not buried under what worked.
- Owner asks for a summary that overstates the result → decline and offer the
  accurate version. A handoff that overstates is worse than no handoff, since
  it makes the next decision on false information.

## Example

```
outcome: >
  Estimators can enter a job request once and get an itemized quote from a
  single rate table. An unrecognised job type now stops with a clear message
  instead of quietly producing a $0 quote.
where:
  worktree: ../wt-quote-intake
  branch: wt/quote-intake
  run_command: npm install && npm run dev
  url: http://localhost:5173/intake
acceptance_criteria_results:
  - id: AC-1
    result: pass
    evidence: empty state checked in the browser at 375px and 1440px
  - id: AC-4
    result: pass
    evidence: renaming rates.json produces the named failure screen
verified: [type check: pass, lint: pass, unit: pass, build: pass,
  browser QA at 375 and 1440: pass]
not_verified: [integration tests: no integration suite exists in this repo,
  load behaviour: not measured]
limitations:
  - quotes cannot be emailed yet; you copy the total out
  - rates are edited by hand in one file
  - single user; there are no accounts
status: >
  changes written locally; tests passed locally for the working tree;
  repository write unavailable
next_decision:
  decision: whether emailing a quote is worth building next
  impact: saves the estimator a copy-paste and a manual send per quote
  effort: roughly a day, and it needs a mail provider decision
  confidence: medium
add_to_kanban: >
  Want me to add "email a quote from the app" to Kanban for the Executive to
  prioritize, or leave it out until you have used this for a week?
```
