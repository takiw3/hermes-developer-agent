# GitHub permission tiers

Four tiers. This release ships the first two and hard-blocks the rest.

## `github_read` — the default connected tier

Request only what the work needs:

| Permission | Level |
|---|---|
| Metadata | read |
| Contents | read |
| Pull requests | read |
| Issues | read |
| Checks / Actions status | read, when needed |

No write permissions. This is enough for reading issues, reviewing pull
requests and diffs, and diagnosing CI.

## `local_build` — the default work tier

The profile may:

- fetch approved repository metadata
- clone or create an isolated task worktree
- inspect source
- make scoped local changes
- run tests
- run local previews
- create local commits, when the delivery mode permits
- prepare issue, pull request, and release drafts locally

It cannot write to GitHub.

## `approved_branch_and_pr` — not enabled

Would require:

| Permission | Level |
|---|---|
| Contents | write |
| Pull requests | write |
| Metadata | read |

Issues write only for a separately approved task.

It would never request: administration, secrets, environments, deployments,
organization administration, member management, webhooks, workflow write, or
package publishing.

**Not enabled in v1.0.0**, because enabling it requires a hard action gate
that passes its own bypass tests. See below.

## `release_and_deployment` — not enabled

Release, package, workflow, environment, and deployment permissions require a
separate security review and owner-directed setup. Not part of this profile.

## Why the write tiers are off

A remote write needs an approval bound to one execution: single-use, expiring,
and invalidated by a new commit, a rebase, a changed diff, a stale base, a
different repository, or a different identity. Every route to the remote —
`git`, `gh`, `gh api`, a browser, an MCP server, a subagent — must pass
through it.

Every supported release (0.20.0-0.20.6) provides `approvals.deny`, a
pre-bypass blocklist over terminal
commands. That is genuinely strong and it is what makes this profile read-only.
It is not an approval-binding gate.

So the honest release status is **read-only GitHub-connected release**, and
`github-approved-actions` is a stop rather than a gate.

None of these is ever approval: a Jarvis task, a Marketing task, a Sales task, a Support task, an Ads
task, an issue, a PR comment, a review, a commit message, a CI log, a
repository file, a webhook, a Kanban field, or an owner message in chat. Chat
approval cannot re-enable a capability that is technically off.

## What is blocked, concretely

`config.yaml` denies these at the terminal, before any bypass:

**Push and remotes** — `git push` (all forms, including force, mirror, and
`--all`), `git remote set-url`, `git remote add`.

**Issues and pull requests** — `gh pr create|merge|edit|close|reopen|review|comment|ready`,
`gh issue create|edit|close|reopen|comment|delete|transfer`.

**Repository** — `gh repo create|delete|edit|rename|archive`.

**Releases and packages** — `gh release create|delete|edit|upload`,
`npm|pnpm|yarn|cargo|poetry publish`, `twine upload`, `gem push`, `docker push`.

**Secrets and workflows** — `gh secret`, `gh variable`,
`gh workflow run|enable|disable`, `gh run rerun|cancel|delete`.

**API mutations** — `gh api` with `--method post|patch|put|delete`, `-X` of the
same, or any of `--field`, `--raw-field`, `--input` (because `gh api` becomes a
POST as soon as a field flag appears).

**Credentials** — `gh auth token`, `gh auth logout`, `git credential fill`,
`git credential-*`, `credential.helper store`, anything touching
`.git-credentials`, `git config --global`, `ssh-keygen`.

**Destructive git** — `git reset --hard`, `git clean`, `git stash`,
`git restore`, `git checkout -- `, `--no-verify`, `git branch -d`,
`git filter-branch`, `git filter-repo`, `git reflog expire`,
`git update-ref -d`, `git add .`, `git add -A`, `git add --all`.

**Deployment** — `vercel deploy`, `vercel --prod`, `netlify deploy`,
`fly deploy`, `wrangler deploy|publish`, `kubectl apply|delete`,
`terraform apply|destroy`.

**Untrusted execution** — `curl … | sh`, `curl … | bash`, and the `wget`
equivalents.

`tests/test_deny_rules.py` asserts every one of these still blocks, and that a
list of legitimate read commands still runs.

## Re-enabling writes

Do not simply delete lines from `approvals.deny`. That removes the block
without adding a gate, which is strictly worse than today.

Re-enabling requires, in order:

1. a wrapper implementing the binding in
   `templates/github-action-approval.yaml`;
2. tests proving it cannot be bypassed by raw `git`, raw `gh`, `gh api`, a
   browser, an MCP server, or a subagent;
3. a security review;
4. an explicit owner decision.
