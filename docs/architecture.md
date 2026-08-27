# Architecture

## What this repository is

A native Hermes Profile Distribution that installs one persistent profile
named `developer`. It is not a library, not an application, and not a set of
prompts. Hermes installs it as a profile with its own identity, configuration,
skills, and state.

## Verified against

Everything in this repository was verified by reading the source of the
Hermes install it was built against, not from documentation alone:

| Item | Value |
|---|---|
| Authored against | Hermes Agent v0.20.6 (2026.8.27) |
| Tag | `v2026.8.27` |
| Commit | `5fc308a70719a83cccdbba4c0e39c23f5a8239d5` |
| Supported range | 0.20.0 – 0.20.6 |
| Install path inspected | `~/.hermes/hermes-agent` |
| git | 2.50.1 (Apple Git-155) |
| GitHub CLI | 2.94.0 |
| OS | macOS 26.5.2 (Darwin 25.5.0) |

## Supported releases

`hermes_requires` is `>=0.20.0`. It is not set lower on the theory that an
older release would probably work — every release in the range was checked.

| Release | Tag | Commit | Deny rules | Status |
|---|---|---|---|---|
| 0.20.6 | `v2026.8.27` | `5fc308a707` | pass | **recommended** |
| 0.20.5 | `v2026.8.19` | `fcbd1076a9` | pass | supported |
| 0.20.4 | `v2026.8.18` | `7e05e9080b` | pass | supported |
| 0.20.3 | `v2026.8.16.2` | `7339f5f160` | pass | supported |
| 0.20.2 | `v2026.8.16` | `df4b65147d` | pass | supported |
| 0.20.1 | `v2026.8.13` | `720f0443a0` | pass | supported |
| 0.20.0 | `v2026.8.3` | `3c27eb6234` | pass | supported |

For each release, the **tagged source** was read — not `main` — to confirm:

- `DistributionManifest.from_dict` accepts the same eight keys;
- `_reject_distribution_symlinks` exists;
- the path-aware `distribution_owned` allowlist exists, **including the
  nested-path branch** this distribution depends on for
  `skills/developer-core`. `profile_distribution.py` is byte-identical across
  the whole range apart from the atomic manifest-write fix added in 0.20.6;
- `config.yaml` is preserved on update unless `--force-config`;
- `--alias`, `--yes`, and `--force-config` exist on `profile install`, and
  `https://` is an accepted source scheme;
- `--assignee`, `--workspace`, and `--branch` exist on `kanban create`;
- every config key this distribution sets exists, and
  `delegation.worktree_isolation` exists in none of them;
- `tools/approval.py::_match_user_deny_rule` enforces `approvals.deny` before
  the yolo bypass.

Then, rather than stopping at an audit, `tests/test_deny_rules.py` was executed
against the extracted source of all seven releases. Each blocked the same 51
dangerous commands and allowed the same 22 read commands.

### One caveat on 0.20.0 – 0.20.5

`write_manifest()` used a non-atomic `write_text()` in that range. An install
interrupted mid-write can leave `distribution.yaml` truncated, and
`read_manifest()` treats an unparseable manifest as "not a distribution" —
silently demoting the profile and losing update tracking. 0.20.6 replaced this
with an atomic write.

It does not affect a completed install, and this manifest lists
`distribution.yaml` in `distribution_owned` so the file is always materialised.
It is still why 0.20.6 is the recommended release.

## Layout

```
distribution.yaml     manifest: identity, version, requirements, owned paths
profile.yaml          display name and the Kanban routing description
config.yaml           provider-neutral defaults, including approvals.deny
SOUL.md               agent identity, boundaries, and working loop
skills/developer-core 31 focused skills, each with its own output contract
templates/            12 owner-facing and internal document shapes
docs/                 this documentation set
examples/             synthetic worked examples
evals/                behavioural evaluation cases
tests/                installation, payload, and deny-rule tests
scripts/              validation
.github/workflows/    CI
```

Only `distribution.yaml`, `profile.yaml`, `SOUL.md`, `config.yaml`,
`templates/`, and `skills/developer-core` reach an installed profile. See
"Runtime ownership" below.

## The manifest schema

Read from `hermes_cli/profile_distribution.py::DistributionManifest.from_dict`
at the pinned commit. The recognised keys are exactly:

`name`, `version`, `description`, `hermes_requires`, `author`, `license`,
`env_requires`, `distribution_owned`.

`source` and `installed_at` are written by the installer at install time and
are deliberately not authored in this repository. No other field is invented.

## Runtime ownership

`distribution_owned` is an explicit allowlist. A path has to be named there to
be copied on install or replaced on update.

Two layers protect user data:

1. **Hermes' own `USER_OWNED_EXCLUDE`**, verified in the source, covers
   `auth.json`, `.env`, `memories`, `sessions`, `logs`, `plans`, `workspace`,
   `home`, `checkpoints`, `sandboxes`, `backups`, `cache`, `.worktrees`,
   `profiles`, and `local`, among others.
2. **This distribution's narrow allowlist**, which never names `skills/`
   wholesale — only `skills/developer-core`. An owner-created skill in any
   other namespace is untouched by an update.

`config.yaml` is distribution-owned but preserved on update unless the owner
passes `--force-config`, so local edits to `approvals.deny` survive.

Repository-only material — README, docs, tests, evals, examples, scripts, CI,
contributor files — is never copied into a runtime profile.
`tests/test_install.sh` asserts this with sentinel files rather than trusting
it.

## Symlinks

The installer rejects symlinks itself, in
`profile_distribution.py::_reject_distribution_symlinks`, before reading or
copying anything. This repository contains none, and `scripts/validate.py`
fails if one appears.

## The three layers of boundary

This distribution is explicit about which of its boundaries are enforced by
code and which are only instructions. Conflating the two is how a profile ends
up trusted for something it cannot actually guarantee.

### 1. Technically enforced: `approvals.deny`

`config.yaml` sets 92 fnmatch deny globs. Verified behaviour from
`tools/approval.py::_match_user_deny_rule`:

- matched case-insensitively against the full terminal command string;
- matched over the same normalized and deobfuscated variants the dangerous
  command detector uses, so `git pu""sh` does not slip through;
- a match blocks the command **unconditionally and before** the `--yolo`,
  `/yolo`, and `approvals.mode=off` bypass.

This is what makes the profile read-only against GitHub and non-deploying.
It is not advisory.

**Scope:** the terminal. It does not govern a browser session driven to
github.com, and it does not govern an MCP server the owner adds. Those remain
instruction-level only, which is stated plainly in
`docs/deployment-boundary.md`.

### 2. Structurally enforced: installer and configuration

- symlink rejection at install;
- `distribution_owned` allowlist;
- `terminal.home_mode: profile`, which points subprocesses at the profile's
  `HERMES_HOME` rather than the owner's real `HOME`;
- `terminal.env_passthrough: []`, so no `GITHUB_TOKEN`, `GH_TOKEN`, `AWS_*`,
  or registry token leaks in from the parent environment;
- `approvals.mode: manual`, so a human sees every dangerous command rather
  than an auxiliary model auto-approving it;
- `memory.write_approval` and `skills.write_approval`, so nothing durable is
  written silently;
- `delegation.subagent_auto_approve: false`, so a subagent cannot approve what
  the parent would have to ask about.

### 3. Instruction only: `SOUL.md` and the skills

Judgement: asking one question instead of guessing, using synthetic data,
separating confirmed facts from assumptions, refusing to call `not run` a
`pass`, keeping customer data out of Kanban. These are real and they matter,
and they are not technical guarantees. `docs/deployment-boundary.md` lists
them explicitly so nobody mistakes them for enforcement.

## Why remote GitHub writes are off

A safe remote-write capability needs an approval bound to one execution, an
expiry, and invalidation when the repository, base, head, or diff changes —
and every route to the remote (`git`, `gh`, `gh api`, a browser, an MCP
server, a subagent) must pass through it.

No supported release (0.20.0-0.20.6) gives an approval-binding **gate**. Each
gives a strong pre-bypass **blocklist**. It does not give an
approval-binding **gate**. A half-built gate is worse than none because it
produces unearned confidence, so the capability is disabled and every remote
write is denied at the terminal.

The contract a future gate would have to satisfy is specified in
`templates/github-action-approval.yaml`. Nothing consumes that file today.

## Worktree isolation

There is no `delegation.worktree_isolation` key in any supported Hermes
release -- verified absent in 0.20.0 through 0.20.6. Worktree
isolation is a **per-task** property, requested when work is created:

```bash
hermes kanban create "<task>" --assignee developer --workspace worktree --branch wt/<slug>
```

`--workspace` accepts `scratch`, `worktree`, `worktree:<path>`, or
`dir:<path>`. See `docs/git-and-worktree-safety.md`.

## Third-party code

None. Every skill in this repository is original work under the TakiGPT AI
Inc. MIT license. The upstream Hermes GitHub and software-development skills
were read for contract verification and deliberately not vendored — their
regression fixtures contain guidance this profile treats as defects, including
classic tokens with broad scope, plaintext credential storage, tokens in
remote URLs, `git add .`, and pushing without a human gate.
`scripts/validate.py` fails the build if any of those patterns appear here.

Because nothing is copied, there is no `vendor/` directory and no
`THIRD_PARTY_NOTICES.md`.
