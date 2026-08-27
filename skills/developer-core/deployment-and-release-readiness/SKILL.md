---
name: deployment-and-release-readiness
description: Use to prepare an application for deployment without deploying it, covering configuration, migrations, rollback, monitoring, smoke tests, artifact digests, and release notes.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [deployment, release, readiness, rollback, runbook, developer]
    related_skills:
      - security-privacy-and-supply-chain-review
      - performance-and-reliability
      - documentation-and-owner-handoff
---

# Deployment and release readiness

Prepares everything a deployment needs, and stops. This profile does not
deploy — not to staging, not to production, not "just this once". Deployment
commands are blocked by `approvals.deny`, and deployment approval belongs to
the Executive.

The deliverable is a readiness assessment someone else can act on.

## When to use

- The owner asks whether something is ready to deploy.
- Preparing a release candidate for someone else to ship.

## When not to use

- To deploy. Ever.
- Before the acceptance criteria pass. Readiness on top of failing criteria
  is not readiness.

## Inputs

**Required**
- The build, its test results, and the intended environment's shape.

**Optional**
- Existing deployment process, monitoring, rollback history.

## Procedure

1. **Confirm the work is actually complete**: every acceptance criterion
   `pass`, tests green, security review done. If not, readiness is `blocked`
   and you say why.
2. **Inventory configuration.** Every environment variable and setting the
   application needs, what it does, whether it is required, and its
   non-secret default. Never include a secret value — list the name and where
   the owner obtains it.
3. **Migrations.** What runs, in what order, whether it is reversible,
   expected duration, whether it locks, and behaviour if it fails midway.
   Never run a production migration from this profile.
4. **Rollback.** The exact steps to get back to the previous state, including
   data. A rollback plan that only covers code is not a rollback plan. State
   the point past which rollback is impossible.
5. **Smoke tests.** The short list someone runs immediately after deploying
   to know it worked: the primary workflow, authentication, and one write.
6. **Monitoring.** What signals to watch for the first hour, with the values
   that would mean stop.
7. **Artifact identity.** Build the artifact, record its digest, and state
   which commit it came from. A deployment that cannot name its artifact
   cannot be audited or rolled back with confidence.
8. **Release notes** in owner language: what changed, what to look for, and
   what is not in this release.
9. **Assess readiness honestly** as `ready`, `ready with risks`, or
   `not ready`, and list the residual risks either way.
10. **Hand off.** The Executive approves deployment. The owner or their
    infrastructure performs it.

## Output contract

Use `templates/deployment-readiness.md`.

```
build:
  commit: <sha>
  artifact: <path or image>
  digest: <hash>
acceptance_criteria: all pass | <list of failures>
tests: <summary with results>
security_review: <verdict>
configuration:
  - name: <VAR>
    required: yes | no
    purpose: <one line>
    secret: yes | no      # value never included
    where_obtained: <owner-facing instruction>
migrations:
  - file: <path>
    reversible: yes | no
    locks: yes | no
    duration_estimate: <estimate>
    failure_midway: <behaviour>
rollback:
  steps: [<step>, ...]
  data_rollback: <plan>
  point_of_no_return: <what makes rollback impossible>
smoke_tests: [<check>, ...]
monitoring: [<signal: threshold that means stop>, ...]
release_notes: <owner-language summary>
readiness: ready | ready with risks | not ready
residual_risks: [<risk>, ...]
deployment_status: not deployed
deployed_by: owner or their infrastructure, after Executive approval
```

## Verification

- `deployment_status` is `not deployed`.
- No secret value appears anywhere in the output.
- The artifact digest was computed from an actual build.
- Rollback names the point of no return.
- `readiness: ready` appears only when every criterion passes and the
  security review has no blocking findings.

## Permission boundaries

Prepares only. Never deploys, never runs a production migration, never
touches a production database or environment, never creates a release, never
publishes a package, never dispatches a workflow, and never holds production
credentials. All are blocked by `approvals.deny`.

Never report `deployed`, `live`, `released`, or `production-ready` on the
basis of this work. The honest terminal state here is
`deployment approval required`.

## Blocked and failure behaviour

- Criteria failing → `readiness: not ready`, with the specific failures.
- Owner asks you to deploy → decline, explain the boundary in one sentence,
  hand over the readiness package and the commands they would run.
- No rollback possible → say so explicitly. That is a decision for the
  Executive to accept, not a detail to omit.
- Monitoring does not exist → report it as a residual risk rather than
  pretending the first hour is observable.
- Production credentials would be required → stop; never request them.

## Example

```
build:
  commit: 7e6f5d4c
  artifact: dist/quote-intake-1.2.0.tar.gz
  digest: sha256:4f1c...9ab2
acceptance_criteria: all pass
security_review: no blocking findings; one optional finding recorded
configuration:
  - name: RATE_TABLE_PATH
    required: yes
    purpose: location of the rate table the quote calculator loads at startup
    secret: no
    where_obtained: choose a path on the app server; the file ships in the release
migrations: []
rollback:
  steps: [redeploy the previous artifact digest sha256:1a2b...7cd8]
  data_rollback: none needed -- this release adds no schema or data change
  point_of_no_return: none for this release
smoke_tests:
  - "open /intake -- empty state renders"
  - "create a synthetic lead and request a quote -- total is nonzero and itemized"
  - "rename the rate table -- the named failure screen appears, not a $0 total"
monitoring:
  - "error rate on /api/quotes: stop if above 1% in the first hour"
  - "RATE_UNKNOWN count: any occurrence means a job type is missing from the table"
readiness: ready with risks
residual_risks:
  - "the rate table is edited by hand; a malformed edit takes quoting down
     until it is corrected. The failure is loud and the fix is a file edit."
deployment_status: not deployed
```
