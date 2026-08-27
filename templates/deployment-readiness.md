# Deployment readiness

- Build:
- Commit SHA:
- Artifact:
- Artifact digest:
- Date:

> This profile does not deploy. This document is a readiness assessment for
> the Executive to approve and the owner or their infrastructure to execute.
> Terminal status here is `deployment approval required`.

## Completeness

| Gate | Result |
|---|---|
| all acceptance criteria pass | not run |
| tests | not run |
| security review | not run |
| browser / accessibility QA | not run |

## Configuration

Names and purposes only. Never a secret value.

| Name | Required | Purpose | Secret | Where the owner obtains it |
|---|---|---|---|---|

## Migrations

| File | Reversible | Locks | Duration estimate | Behaviour if it fails midway |
|---|---|---|---|---|

- Production migration run by this profile: **no**

## Rollback

- Steps:
- Data rollback:
- Point of no return: <what makes rollback impossible — state it even if the
  answer is "none for this release">

## Smoke tests

The short list to run immediately after deploying.

1.
2.
3.

## Monitoring

| Signal | Threshold that means stop |
|---|---|

## Release notes

Owner language. What changed, what to watch for, what is deliberately not in
this release.

## Assessment

- Readiness: ready | ready with risks | not ready
- Residual risks:
- Deployment status: **not deployed**
- Deployment performed by: owner or their infrastructure, after Executive approval
