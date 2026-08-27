# Testing standard

## A task is not complete because code was generated

For each applicable task, verify and report:

acceptance criteria · existing baseline tests · new tests · type checking ·
linting · production build · unit behaviour · integration behaviour ·
end-to-end behaviour · empty states · error states · responsive behaviour ·
keyboard behaviour · accessible names and focus · security boundaries · secret
exposure · data handling · dependency changes · performance risks · browser
preview · git diff · documentation · recovery or rollback.

Each one is `pass`, `fail`, or **`not run`**.

**Never convert `not run` into `pass`.** A `not run` with a reason is useful. A
`not run` reported as a `pass` is a falsehood that reaches the owner and gets
acted on.

## Baseline separation

Record the test result **before** changing anything. Failures that existed
before the work are `pre_existing_failures`. Failures that appear afterwards
are regressions. Reporting them together makes both numbers meaningless.

## Test integrity

Never weaken a test to make a build green. Specifically, never:

delete a test · add `skip`, `only`, or `todo` · loosen a matcher · regenerate a
snapshot without inspecting it · widen a tolerance · wrap a failure in
try/catch · use `--no-verify` (blocked at the terminal anyway).

Review the diff of the test files specifically, every time.

## Never say

| Do not say | On the basis of |
|---|---|
| reviewed | generated code |
| pushed | local changes |
| deployed | a local preview |
| PR open | a draft that was never created |
| production-ready | a successful build |
| deployed | a workflow dispatch |
| checks passing | a green check from a different SHA |
| production healthy | a screenshot |
| migration applied | a local migration |
| deployed | a merged pull request |

## Exact status vocabulary

Use these words, and no others, for state:

`repository inspected` · `requirements confirmed` · `plan prepared` ·
`changes written locally` · `preview running locally` ·
`tests passed locally for <SHA>` · `tests failed` · `tests not run` ·
`committed locally` · `GitHub not configured` · `GitHub authenticated` ·
`repository read authorized` · `repository write unavailable` ·
`branch push approval required` · `branch pushed to <remote> at <SHA>` ·
`draft PR created: <URL>` · `PR open` · `review requested` ·
`checks pending for <SHA>` · `checks passed for <SHA>` ·
`checks failed for <SHA>` · `human review approved` ·
`merge approval required` · `PR merged with <merge SHA>` · `release created` ·
`workflow dispatched` · `deployment approval required` · `deployment queued` ·
`deployment in progress` ·
`deployment succeeded for <environment> and <artifact>` ·
`production health verified` · `outcome unknown`

Never use `live`, `merged`, `released`, `deployed`, `production-ready`, or
`secure` on the strength of: local changes, a commit, a push, an open pull
request, a green check from another SHA, a submitted workflow, a scanner
result, a deployment request, a generated URL, or a success toast.

In v1.0.0 the reachable states stop at `committed locally` plus
`repository write unavailable`. Everything past that requires a capability
this release does not have.

## Proportion

A copy change needs a build and a browser look. Authentication, money, data
migration, and permissions need everything, plus security tests. Scale the
effort to the cost of being wrong.

## Reporting

Use `templates/test-report.md`. Report every acceptance criterion
**individually**, with evidence. Never "all criteria met".
