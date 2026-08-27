---
name: automation-workflow-development
description: Use to build an automation with a dry run first, explicit field mapping, idempotency, duplicate prevention, retries, timeouts, a failure queue, approval gates, an audit trail, and rollback, before it is ever pointed at a live system.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [automation, workflow, idempotency, dry-run, audit, developer]
    related_skills:
      - integration-development
      - backend-api-and-data-development
      - ai-tool-and-agent-development
---

# Automation workflow development

An automation is a program that acts without anyone watching. The dangerous
part is never the happy path — it is the retry that sends the invoice twice
and the mapping error that emails the wrong customer four hundred times.

Dry run first, always.

## When to use

- Building a trigger-driven workflow between systems.
- Automating a manual process the owner performs repeatedly.

## When not to use

- One-off data moves. Do those explicitly and review the result.
- Anything pointed at production before a dry run has passed.

## Inputs

**Required**
- Trigger, source system, destination system, and the action to take.
- Field mapping.
- What "already done" means for a record.

**Optional**
- Expected volume, rate limits, retention, approval requirements.

## Procedure

1. **Define the trigger precisely**: event, schedule, or manual. If
   scheduled, note that this profile ships no active cron — scheduling is a
   separate, explicit owner opt-in.
2. **Define inputs and the exact field mapping**, field by field, with types
   and transformations. Most automation defects are mapping defects.
3. **Define identity.** Which field makes a record unique across both
   systems. Without this there is no idempotency and no duplicate prevention.
4. **Make every action idempotent.** Running the automation twice over the
   same input must produce one result. Use an idempotency key or an upsert
   against a stable identity.
5. **Prevent duplicates explicitly**, with a processed-record store, not with
   a hope that the trigger fires once.
6. **Define retries**: which errors are retryable, backoff, and a maximum.
   Never retry a non-idempotent action. Never retry into an ambiguous result
   — inspect actual state first.
7. **Define timeouts** on every outbound call.
8. **Respect rate limits**, and back off on 429 rather than hammering.
9. **Build a failure queue.** Failed items land somewhere a human can see and
   replay them. Silent failure is worse than loud failure.
10. **Place approval gates** on anything that sends, charges, publishes, or
    changes a customer record.
11. **Write an audit trail**: what ran, when, on which record, what changed,
    and the outcome.
12. **Define rollback**: how to undo a run that should not have happened.
13. **Build the dry run first and make it the default.** It reads everything,
    computes everything, writes nothing, and reports exactly what it would
    have done, record by record.
14. **Test against synthetic fixtures**, including a duplicate, a malformed
    record, a rate-limit response, and a timeout.
15. **Leave it inactive.** Activation against live systems requires owner
    approval and a passing end-to-end test on non-sensitive data.

## Output contract

```
trigger: <event | schedule | manual>
source: <system>
destination: <system>
field_mapping: [<source.field -> dest.field : transform>, ...]
identity_field: <field>
idempotency: <mechanism>
duplicate_prevention: <mechanism>
retries: <which errors, backoff, max>
timeouts: <per call>
rate_limits: <handling>
failure_queue: <where failures land and how they are replayed>
approval_gates: [<action requiring a human>, ...]
audit_trail: <what is recorded and where>
rollback: <how to undo a run>
dry_run:
  default: yes
  result: <what it reported over the fixtures>
tests: [<scenario: pass|fail|not run>, ...]
activation_status: inactive
live_systems_touched: none
```

## Verification

- `dry_run.default` is `yes` and the live path requires an explicit flag.
- Running the automation twice over the same fixture produces one result;
  this is tested, not asserted.
- A malformed record lands in the failure queue and does not stop the run.
- `activation_status` is `inactive` and `live_systems_touched` is `none`.
- Every destination write has either an approval gate or an idempotency key.

## Permission boundaries

Builds and dry-runs locally against synthetic fixtures. Never activates
against live systems, never writes to a production destination, never
schedules itself, and never sends a real message to a real customer.

## Blocked and failure behaviour

- Owner asks to point it at production now → refuse activation, deliver the
  dry run over synthetic fixtures, and state the two conditions for
  activation: owner approval and a passing end-to-end non-sensitive test.
- Identity field cannot be established → stop and ask one question. Without
  it, duplicate prevention is not possible and the automation is unsafe.
- Destination has no idempotent write → require an approval gate on every
  action, and say so plainly.
- Ambiguous result from the destination → do not retry. Inspect the actual
  remote state first.

## Example

Approval-based content workflow, built and deliberately left off:

```
trigger: manual
identity_field: content_item.slug
idempotency: upsert on slug + revision hash
duplicate_prevention: processed table keyed on (slug, revision_hash)
retries: >
  429 and 5xx only, exponential backoff, max 3. 4xx other than 429 goes
  straight to the failure queue -- retrying a validation error just produces
  the same validation error three more times.
approval_gates: [publish, notify subscribers]
dry_run:
  default: yes
  result: >
    12 synthetic items: 9 would be created, 2 skipped as already processed,
    1 routed to the failure queue for a missing title. Nothing was written.
tests:
  - "runs twice over the same fixture -> 9 creates, then 0: pass"
  - "malformed record -> failure queue, run continues: pass"
  - "429 response -> backs off and succeeds on retry 2: pass"
activation_status: inactive
live_systems_touched: none
```
