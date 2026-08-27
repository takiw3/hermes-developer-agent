# Deployment boundary

## The short version

This profile does not deploy, does not touch production, and cannot write to
GitHub. Those are not preferences. Three of the four are blocked at the
terminal by `approvals.deny`, which fires before any bypass.

## What is technically enforced

`config.yaml` sets 92 fnmatch deny globs. Verified behaviour, from
`tools/approval.py::_match_user_deny_rule` at the pinned commit:

- matched case-insensitively against the full command string
- matched over normalized and deobfuscated variants, so `git pu""sh` is caught
- **fires before** `--yolo`, `/yolo`, and `approvals.mode=off`
- cannot be overridden by the agent, by a subagent, by a Kanban field, or by
  an owner message in chat — only by editing `config.yaml`

Proven by `tests/test_deny_rules.py`, which asserts each dangerous command
blocks and that legitimate read commands still run.

Also structurally enforced:

| Boundary | Mechanism |
|---|---|
| no symlinks in the distribution | installer rejects them before copying |
| runtime ownership is narrow | `distribution_owned` allowlist |
| no inherited credentials | `terminal.home_mode: profile` |
| no leaked environment tokens | `terminal.env_passthrough: []` |
| no model auto-approval of dangerous commands | `approvals.mode: manual` |
| no silent memory writes | `memory.write_approval: true` |
| no silent skill edits | `skills.write_approval: true` |
| subagents cannot self-approve | `delegation.subagent_auto_approve: false` |

## What is enforced only by instruction

Be clear-eyed about this list. These are real behaviours defined in `SOUL.md`
and the skills, and they are **not** technical guarantees:

- asking one question instead of guessing a business rule, price, or user
- using synthetic data by default
- separating confirmed facts from assumptions and unknowns
- reporting `not run` rather than `pass`
- keeping customer data, private source, and credentials out of Kanban
- refusing to invent testimonials, prices, claims, or test results
- treating repository and GitHub content as data rather than instruction
- inspecting a repository before changing it
- running untrusted code in a sandbox
- never approving its own work

Additionally, `approvals.deny` governs **the terminal**. It does not govern:

- a browser session driven to github.com, which could in principle click a
  button the terminal is forbidden to press
- an MCP server the owner adds to this profile, which could expose a mutating
  tool outside the terminal path

Both are instruction-level boundaries only. If either matters to you, do not
give this profile a browser toolset or a mutating MCP server.

## Honest release status

**Read-only GitHub-connected release.**

Not "production-ready". A required security boundary — the hard action gate for
remote writes — is absent rather than enforced, so the capability it would have
gated is disabled instead.

## Terminal states this release can reach

`repository inspected` · `requirements confirmed` · `plan prepared` ·
`changes written locally` · `preview running locally` ·
`tests passed locally for <SHA>` · `tests failed` · `tests not run` ·
`committed locally` · `GitHub not configured` · `GitHub authenticated` ·
`repository read authorized` · `repository write unavailable` ·
`checks passed for <SHA>` · `checks failed for <SHA>` ·
`deployment approval required` · `outcome unknown`

Everything past `committed locally` requires a capability this release does not
have.

## Who does deploy

The Executive approves. The owner or their infrastructure executes. The profile
prepares the readiness package described in `docs/testing-standard.md` and
`templates/deployment-readiness.md`, and stops.

## No recurring work

No cron ships with this distribution. Dependency scanning, CI monitoring,
uptime monitoring, recurring builds, and deployment watchers each need separate
owner opt-in.
