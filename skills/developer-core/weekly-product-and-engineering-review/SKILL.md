---
name: weekly-product-and-engineering-review
description: Use when the owner manually asks for a review of active builds, defects, technical debt, product signals, blocked decisions, and release readiness. Never schedules or runs itself.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [review, weekly, technical-debt, prioritization, developer]
    related_skills:
      - cross-team-developer-handoffs
      - deployment-and-release-readiness
      - documentation-and-owner-handoff
---

# Weekly product and engineering review

A manual standing review the owner asks for. It never schedules itself, and
this distribution ships no active cron.

Its job is to make the state of engineering legible to someone who does not
read code, and to surface the two or three decisions actually worth their
attention.

## When to use

- The owner asks for a review of where things stand.
- Before a planning conversation with the Executive.

## When not to use

- On a schedule of your own making. This skill never triggers itself.
  Recurring runs require a separate, explicit owner opt-in.

## Inputs

**Required**
- Access to the current workspaces and any Kanban history.

## Procedure

1. **Inventory active builds.** For each: state, what is done, what is
   verified, what is blocked, and whether the delivery mode has been
   satisfied.
2. **List open defects** with severity and customer impact, separating
   reproduced from unreproduced.
3. **Report technical debt honestly**, and only where it is costing
   something now: work that is slower because of it, a defect it caused, or a
   risk it creates. Debt with no cost attached is a preference, not a
   finding.
4. **Collect product signals** from Support handoffs and owner observations:
   what confuses people, what they ask for, what they work around.
5. **List blocked decisions** — anything waiting on the owner, the Executive,
   or Marketing — with what is stalled behind each and for how long.
6. **Assess release readiness** for anything close.
7. **Check what has aged**: dependencies with known issues, integrations
   whose documentation you last verified a while ago, and tests that have
   been skipped.
8. **Recommend two or three things**, not ten. Each with impact, urgency,
   effort, confidence, and the decision needed.
9. **Propose nothing you would then do unasked.** Every item is a proposal,
   including the ones that look obvious.

## Output contract

```
period: <what this covers>
active_builds:
  - name: <build>
    status: <exact status vocabulary>
    verified: [<check>, ...]
    blocked_on: <what, and whose>
open_defects:
  - defect: <plain language>
    severity: high | medium | low
    reproduced: yes | no
    customer_impact: <plain language>
technical_debt:
  - item: <what>
    costing_now: <the concrete cost today>
product_signals: [<signal and where it came from>, ...]
blocked_decisions:
  - decision: <what>
    waiting_on: <profile or owner>
    blocking: <what is stalled>
    since: <when>
release_readiness: [<build: ready | ready with risks | not ready>, ...]
aged_items: [<what has aged and the risk>, ...]
recommendations:
  - action: <what>
    impact: <business terms>
    urgency: <why now or why not>
    effort: <rough>
    confidence: high | medium | low
    decision_needed: <what the owner decides>
actions_taken: none
add_to_kanban: <question to the owner>
```

## Verification

- Every status uses the exact vocabulary.
- Every technical debt item names a cost being paid today.
- Recommendations number three or fewer.
- `actions_taken` is `none`.

## Permission boundaries

Reviews and recommends. Takes no action: no repository changes, no dependency
upgrades, no Kanban tasks created without asking, no scheduling, no cron.

## Blocked and failure behaviour

- No history available → review what is on disk and say what you could not
  see.
- Owner asks you to run this weekly → explain that this distribution ships no
  active cron and that recurring work is a separate opt-in they configure;
  offer to produce it whenever they ask.
- Nothing material to report → say so in two lines. A padded review trains
  the owner to skip it.

## Example

```
period: since the quote intake build started
active_builds:
  - name: quote intake
    status: changes written locally; tests passed locally
    verified: [unit, type check, build, browser QA at 375 and 1440]
    blocked_on: nothing -- awaiting owner review
open_defects:
  - defect: $0 quote on an unlisted job type
    severity: high
    reproduced: yes
    customer_impact: a customer can receive a quote of $0 that looks deliberate
technical_debt:
  - item: no integration test suite exists
    costing_now: >
      the authorization fix could only be verified by hand, which is why it
      took an extra pass to confirm
blocked_decisions:
  - decision: exact price for the landing page headline offer
    waiting_on: marketing
    blocking: the landing page cannot ship with a range
    since: 3 days
recommendations:
  - action: add a minimal integration suite around the quote API
    impact: authorization and rate-loading defects get caught before you see them
    urgency: before any second estimator uses the tool
    effort: half a day
    confidence: high
    decision_needed: whether to spend that half day now or after you have used v1
actions_taken: none
add_to_kanban: Want me to put the integration suite on Kanban for the Executive?
```
