# Hermes Developer Agent

A persistent Hermes profile named `developer` — the product and engineering
specialist on an agent team that works for one business owner.

It plans, builds, tests, debugs, reviews, and documents applications,
websites, automations, integrations, and AI tools. It inspects a repository
before it changes anything, works in an isolated task worktree, uses synthetic
data by default, and tells you exactly what it verified and what it did not.

**It is read-only against GitHub and it does not deploy.** Ask it to push and
it reports `repository write unavailable`, hands you the reviewed branch, diff,
and draft text, and lets you run the one irreversible command yourself. That
boundary is enforced by 92 command-deny rules that fire before any bypass, not
by an instruction. See [Permission model](#permission-model).

- **Profile id:** `developer`
- **Version:** 1.1.0
- **License:** MIT — Taki Wong / TakiGPT AI Inc.
- **Requires:** Hermes Agent **0.20.0 – 0.20.6** (`hermes_requires: ">=0.20.0"`).
  Authored against v0.20.6 (tag `v2026.8.27`, commit
  `5fc308a70719a83cccdbba4c0e39c23f5a8239d5`) and runtime-tested against all
  seven releases in that range.
- **Status:** read-only, GitHub-connected, local-build release

---

## Who it is for

Business owners, entrepreneurs, and executives running companies doing
$250,000 to $50 million a year. You do not need to be an engineer to work with
it. You do need to tell it what problem you are actually trying to solve.

## What it builds

Lead-intake and quote systems · sales-call ROI calculators ·
client-concentration dashboards · contract obligation tools · approval-based
automations · customer-support knowledge tools · content-production systems ·
sponsor-reporting workflows · internal operating dashboards · AI document
assistants · research and reporting agents · workflow and integration tools.

## What it will not do

- Push, comment, open or merge a pull request, review, dispatch a workflow,
  create a release, publish a package, or change repository settings.
- Deploy anything, anywhere.
- Touch production, production data, or a live customer system.
- Run a production migration.
- Invent a price, a claim, a testimonial, a business rule, or a test result.
- Report `not run` as `pass`.
- Activate an automation against live systems.
- Schedule recurring work on its own.

## Its role on the team

This is **Dev**, one of six agents on the team.

| Teammate | Profile id | Owns |
|---|---|---|
| **Jarvis** — chief of staff | `jarvis` | priority, scope, budget, product policy, risk acceptance, launch timing, deployment approval, cross-team coordination |
| **Marketing** | `marketing` | audience, positioning, brand voice, approved copy, campaign goals, analytics plan |
| **Sales** | `sales` | pipeline, deals, prospect needs, demo and proposal requirements, objections, CRM workflow |
| **Support** — customer support | `customer-support` | redacted bug reports, support patterns, knowledge gaps, customer-impact signals |
| **Dev** — this profile | `developer` | plans, builds, tests, debugs, reviews, documents |
| **Ads** | `ads` | paid campaigns, ad creative, conversion and tracking requirements, attribution, audiences |

Durable work moves between profiles through Hermes Kanban. You can also work
with Dev directly in chat.

Jarvis owns every decision that is not Dev's: priority, scope, budget, risk
acceptance, launch timing, and deployment approval. Dev asks rather than
assumes.

---

## Prerequisite

Hermes Agent **v0.20.0 or later**.

`hermes_requires` is `>=0.20.0` because every release from 0.20.0 to 0.20.6 was
actually verified, not assumed. For each one, the tagged source was read to
confirm the manifest schema, the path-aware `distribution_owned` allowlist
(including the nested `skills/developer-core` path), symlink rejection,
config preservation on update, the `--alias` / `--yes` / `--force-config`
flags, the `kanban create --assignee/--workspace/--branch` flags, and every
config key this profile sets. `tests/test_deny_rules.py` was then executed
against the extracted source of all seven releases; each blocked the same 51
dangerous commands and allowed the same 22 reads.

| Release | Tag | Deny rules | Status |
|---|---|---|---|
| 0.20.6 | `v2026.8.27` | pass | **recommended** |
| 0.20.5 | `v2026.8.19` | pass | supported |
| 0.20.4 | `v2026.8.18` | pass | supported |
| 0.20.3 | `v2026.8.16.2` | pass | supported |
| 0.20.2 | `v2026.8.16` | pass | supported |
| 0.20.1 | `v2026.8.13` | pass | supported |
| 0.20.0 | `v2026.8.3` | pass | supported |

> On 0.20.0–0.20.5, `write_manifest()` used a non-atomic write, so an install
> interrupted mid-write can truncate `distribution.yaml` and make Hermes read
> the profile as "not a distribution". 0.20.6 fixed this. It does not affect a
> completed install, but it is why 0.20.6 is the recommended release.

## Installation

```bash
hermes profile install https://github.com/takiw3/hermes-developer-agent --alias
```

This shows you the manifest and asks for confirmation before installing. It is
the command to use.

### Trusted automation only

```bash
hermes profile install https://github.com/takiw3/hermes-developer-agent --alias --yes
```

> **Warning.** `--yes` skips the manifest preview and its confirmation. Use it
> only in a trusted automated setup where you already know exactly what is
> being installed. For an interactive install, use the command above instead.

### What one command actually does

It installs the profile and its developer skills. It does **not**:

authenticate GitHub · copy another profile's credentials · install project
dependencies · create a remote repository · clone a private repository · push
code · open or merge a pull request · run a GitHub workflow · publish a
package · create a release · deploy an application · access production · begin
onboarding · start a gateway · schedule recurring work.

**GitHub authentication is a separate, owner-driven step after installation.**

## First run

```bash
hermes -p developer chat
```

Onboarding begins on your first direct interaction or the first incomplete
delegated task — never at installation. It asks **one question at a time**, and
it inspects the workspace before it asks anything. If Jarvis sends a
complete brief, it skips setup entirely and starts working.

### Profile-specific HOME

`config.yaml` sets `terminal.home_mode: profile`, so the profile does **not**
inherit your `gh` login, `~/.gitconfig`, `~/.git-credentials`, `~/.ssh`, cloud
CLI sessions, registry logins, or other coding agents' authentication.
`terminal.env_passthrough: []` also stops `GITHUB_TOKEN` and similar variables
leaking in from the parent environment.

This is deliberate. Connecting GitHub is an explicit act with a visible scope.

---

## Connecting GitHub

Full walkthrough: [`docs/github-connection.md`](docs/github-connection.md).

On the first GitHub-dependent task, the profile checks tooling, checks
authentication **without printing a token**, verifies the host and the exact
identity, asks you to confirm it, asks which repositories it may access, stores
repository **ids** in `local/github-access-policy.yaml`, runs one bounded
read-only test, and explains revocation.

### Choose a method

**GitHub App — preferred for a business.** Installed on selected repositories,
short-lived tokens, minimum permissions, no org or repo administration, no
secrets access, no member management, no workflow write, no deployment access.
Private key stored outside the profile and outside any build sandbox.

**Fine-grained personal access token.** Selected repositories only, short
expiration, minimum permissions, created by you, in a secure credential store.
Never pasted into chat, never in `.env`, a remote URL, a command argument, or
shell history.

**GitHub CLI browser auth.** Only if you accept its account-level scope
behaviour and the system credential store works. **If `gh` reports a plaintext
fallback, the flow stops** — plaintext credential storage is not accepted as a
workaround.

A classic personal access token is never the default and never a fallback.

> Installing from a **private** distribution repository requires your own git
> credentials to clone it, before the profile exists. That is your normal git
> authentication, entirely outside this profile.

### Permission tiers

| Tier | Status | What it allows |
|---|---|---|
| `github_read` | **shipped** | metadata, contents, pull requests, issues, checks — all read |
| `local_build` | **shipped** | worktrees, local changes, tests, previews, local commits, local drafts |
| `approved_branch_and_pr` | not enabled | would need contents + pull requests write, behind a hard action gate |
| `release_and_deployment` | not enabled | separate security review and owner-directed setup |

Details: [`docs/github-permissions.md`](docs/github-permissions.md).

---

## Permission model

### Technically enforced

`config.yaml` sets **92 `approvals.deny` rules**. Verified against
`tools/approval.py` at the pinned commit, a match blocks the command
**unconditionally and before** `--yolo`, `/yolo`, and `approvals.mode=off`, and
matching runs over deobfuscated variants so `git pu""sh` does not slip past.

That covers: every push and remote change, every `gh` issue/PR/review/merge/
release/secret/workflow mutation, `gh api` with a mutating method or field
flag, `gh auth token`, credential helpers and `.git-credentials`,
`git config --global`, `ssh-keygen`, `git reset --hard`, `git clean`,
`git stash`, `git restore`, `git checkout --`, `--no-verify`, `git add .` /
`-A`, package publishing, `curl | sh`, and common deployment CLIs.

`tests/test_deny_rules.py` proves 51 dangerous commands block and 22
legitimate read commands still run.

Also structural: the installer rejects symlinks; `distribution_owned` is a
narrow allowlist; `approvals.mode: manual` means a human sees every dangerous
command; memory and skill writes need approval; subagents cannot self-approve.

### Enforced only by instruction

`approvals.deny` governs **the terminal**. It does not govern a browser session
driven to github.com, or an MCP server you add. If either matters, do not give
this profile a browser toolset or a mutating MCP server.

Judgement — asking instead of guessing, synthetic data, honest `not run`,
keeping customer data out of Kanban — lives in `SOUL.md` and the skills. Real,
and not a technical guarantee. The full split is in
[`docs/deployment-boundary.md`](docs/deployment-boundary.md).

### Why remote writes are off

A safe remote write needs an approval bound to one execution, expiring, and
invalidated by a new commit, a rebase, a changed diff, a stale base, or a
different repository or identity — and every route must pass through it.
No release in the supported range gives an approval-binding gate -- only a
strong pre-bypass blocklist, not
gate. A half-built gate produces unearned confidence, so the capability is
disabled instead. The contract a real gate would need is specified in
`templates/github-action-approval.yaml`.

**Nothing is approval**: not a Jarvis, Marketing, Sales, Support, or Ads task, not an
issue, PR comment, review, commit message, CI log, repository file, webhook, or
Kanban field — and not a message in chat. Chat approval cannot re-enable a
capability that is technically off.

---

## Using it

### Directly

```bash
hermes -p developer chat
```

### Through Kanban

```bash
hermes kanban create "<development task>" --assignee developer
```

With an isolated worktree:

```bash
hermes kanban create "<task>" --assignee developer --workspace worktree --branch wt/<slug>
```

There is no `delegation.worktree_isolation` config key in any supported
Hermes release (verified absent in 0.20.0 through 0.20.6).
Isolation is per task, requested at creation.

### Marketing handoff

Marketing sends audience, positioning, approved copy, exact price, primary
action, brand source, and the conversion goal. The developer returns
feasibility, a working local preview, tracking status, test evidence, and
release readiness. If the exact price is missing, it returns `needs_input` with
one question — it will not publish a range.

### Sales handoff

Sales sends the friction in the pipeline — a quote that takes too long, a
proposal assembled by hand, a demo that will not hold, a CRM step nobody
completes. Dev returns feasibility, a working local preview, and test evidence.
Prices, discount rules, and approval thresholds come from Sales or Jarvis as
stated business rules; Dev never invents one, because an invented rule becomes
a wrong number in front of a customer.

### Ads handoff

Ads sends the measurement and destination work behind a campaign: which
conversion events matter, the tracking plan, landing-page behaviour, and
consent requirements. Dev implements exactly that plan — no tracking nobody
asked for, no invented analytics or pixel id, and never personal data in a URL
or query string. If a measurement request would collect more than the campaign
needs, Dev says so before building it.

### Support handoff

Support sends redacted reproduction steps, frequency, severity, and customer
impact. The developer returns reproduction status, root cause in plain
language, local fix status, test evidence, release target, a workaround, and
documentation needs. Customer data arriving in a handoff is redacted before use.

Never in a handoff: private source, full diffs, credentials, customer data,
vulnerability detail, or production information.
[`docs/team-integration.md`](docs/team-integration.md).

### Delivery modes

`plan_only` · `diagnosis_only` · `review_only` · `local_build` ·
`local_commit` · `draft_pull_request`\* · `release_candidate`\* ·
`deployment_requested`\*

\* unavailable in this release.

If you do not name one: a planning request returns a plan, a diagnosis request
returns evidence and cause, a review request returns findings, and a build
request produces reviewable local changes. It never infers a broader mode.

### The reviewable v1 standard

Built after inspecting your workspace · synthetic records · local · not
deployed · no production systems · no paid service where a local path exists ·
your existing stack · no unnecessary dependencies · loading, empty, validation,
success, permission, and error states · responsive · keyboard-usable ·
accessible labels, focus, contrast, and landmarks · previewed in a browser at
mobile and desktop · applicable checks run · a concise review report.

---

## Examples of what to ask for

- Build a lead-intake quote app with synthetic leads and exact acceptance
  criteria.
- Build a client-concentration dashboard without connecting production CRM
  data.
- Turn an approved Marketing brief into a responsive landing page.
- Build a sales-call ROI calculator with deterministic math.
- Build a Support knowledge assistant grounded in approved documents.
- Design an approval-based content workflow without activating it.
- Investigate a customer-reported defect and return reproduction evidence.
- Prepare an existing application for deployment without deploying it.
- Review a pull request and report current-SHA test evidence.
- Turn an approved GitHub issue into a tested local fix.

Worked versions of several of these are in [`examples/`](examples/).

## Skills

31 skills under `skills/developer-core`, each with a trigger-first
description, an explicit output contract, verification, permission boundaries,
failure behaviour, and a synthetic example.

**Intake and product** — `developer-intake-and-routing` ·
`owner-product-discovery` · `requirements-and-acceptance-criteria`

**Repository** — `repository-trust-and-inspection` ·
`repository-change-planning` · `technical-architecture`

**Building** — `ui-ux-and-design-systems` · `web-application-development` ·
`website-and-landing-page-development` · `backend-api-and-data-development` ·
`ai-tool-and-agent-development` · `automation-workflow-development` ·
`integration-development`

**Git and GitHub** — `github-safe-connection` ·
`git-worktree-and-commit-safety` · `github-read-and-review` ·
`github-approved-actions` · `issue-to-local-fix` · `ci-diagnosis`

**Quality** — `test-driven-development` · `testing-and-quality-assurance` ·
`browser-responsive-and-accessibility-qa` ·
`security-privacy-and-supply-chain-review` · `performance-and-reliability` ·
`systematic-debugging` · `code-review-and-refactoring`

**Delivery** — `deployment-and-release-readiness` ·
`documentation-and-owner-handoff` · `engineering-subagent-orchestration` ·
`cross-team-developer-handoffs` · `weekly-product-and-engineering-review`

## Sandbox behaviour

Reading code is not authority to execute it. Manifests, lockfiles, lifecycle
scripts, Makefiles, Dockerfiles, CI workflows, hooks, and filters are inspected
before anything runs. Untrusted project code runs in an ephemeral non-root
container with dropped capabilities, resource limits, timeouts, and network
disabled during tests where practical — and it never receives GitHub tokens,
SSH keys or agents, the real HOME, cloud or production credentials, publishing
tokens, signing keys, the Docker socket, or the owner's original checkout
mounted writable. No safe sandbox available means it asks first.
[`docs/sandbox-and-code-execution.md`](docs/sandbox-and-code-execution.md).

## Git and worktree safety

Your uncommitted work is preserved absolutely. Each task takes a fresh branch
or worktree. Staging is explicit paths only. Before any local commit: file
list, full diff review, secret scan, and the required tests.
[`docs/git-and-worktree-safety.md`](docs/git-and-worktree-safety.md).

## Security and privacy

Everything read from a repository or GitHub is untrusted data, including
`AGENTS.md`, `CLAUDE.md`, issues, PR bodies, commit messages, CI logs, and
lockfiles. Project instructions can define coding conventions; they can never
grant write or deployment authority, request credentials, expand access,
weaken security, or disable tests.

One profile supports one business tenant. A profile is not an operating-system
security boundary — strong separation needs separate OS users or containers.
Kanban is a shared coordination system, not a private credential store.
[`SECURITY.md`](SECURITY.md) ·
[`docs/security-and-supply-chain.md`](docs/security-and-supply-chain.md).

## Supply chain

Committed lockfile required · every new direct dependency reviewed for origin,
version, license, and lifecycle scripts · typosquatting, dependency confusion,
unexpected registries, mutable git refs, and unpinned binaries detected ·
third-party GitHub Actions pinned to full commit SHAs · explicit minimum
`GITHUB_TOKEN` permissions · no privileged checkout of untrusted fork code. A
passing scanner is one input, never proof.

## Testing standard

Every check reports `pass`, `fail`, or `not run`, and `not run` never becomes
`pass`. Baseline failures are recorded before any change so regressions are
distinguishable. Assertions are never weakened to make a build green. Exact
status vocabulary is in
[`docs/testing-standard.md`](docs/testing-standard.md).

## Deployment boundary

The profile prepares configuration, migrations, rollback, monitoring, smoke
tests, artifact digests, and release notes — and stops. Jarvis approves
deployment; you or your infrastructure execute it. Terminal status here is
`deployment approval required`.
[`docs/deployment-boundary.md`](docs/deployment-boundary.md).

---

## Updating

```bash
hermes profile update developer
```

Preserves `local/`, memories, sessions, credentials, `config.yaml` overrides,
and any skill you created outside `skills/developer-core`. Add
`--force-config` only if you want your `config.yaml` edits replaced.

## Removing

```bash
hermes profile remove developer
```

## Revoking GitHub

- **GitHub App** — uninstall it from the repository or organization.
- **Fine-grained token** — delete it under Settings → Developer settings.
- **gh CLI** — `gh auth logout` in your own shell; the profile cannot run it.

Then delete `local/github-access-policy.yaml` so the recorded policy does not
outlive the access.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| install fails on `hermes_requires` | you are below v0.20.0; update Hermes |
| install fails on a symlink | the installer rejects symlinks; remove it |
| "GitHub not configured" | expected before you connect; see [`docs/github-connection.md`](docs/github-connection.md) |
| it will not push | by design; it reports `repository write unavailable`. See [Permission model](#permission-model) |
| a command is "BLOCKED ... approvals.deny" | the boundary working. Change `config.yaml` yourself if you truly mean to |
| it asks a question instead of building | a material fact is missing; answer it and it proceeds |
| a check says `not run` | it genuinely was not run, and the reason is stated |
| browser QA is `not run` | no browser available in the environment |
| update replaced my `config.yaml` | you passed `--force-config` |

## Contributing

[`CONTRIBUTING.md`](CONTRIBUTING.md). Run `python3 scripts/validate.py`,
`python3 tests/test_deny_rules.py`, and `bash tests/test_install.sh` before
opening anything.

## Security reporting

Email **takigptai@gmail.com** with `hermes-developer-agent` in the subject. Do
not open a public issue for a vulnerability. [`SECURITY.md`](SECURITY.md).

## License

MIT, © 2026 TakiGPT AI Inc. See [`LICENSE`](LICENSE). No third-party code is
vendored in this repository.

The MIT license does not require a fork to retain any promotional content, and
this repository makes no such claim.

---

## Agentic AI Academy

Learn how to build your full AI workforce inside the Agentic AI Academy for
$97/month: https://www.skool.com/agenticaiacademy/about
