# Security policy

## Reporting a vulnerability

Email **takigptai@gmail.com** with `hermes-developer-agent` in the subject.

Please include: what you found, how to reproduce it, what an attacker or an
accident achieves with it, and the version or commit. Do not open a public
issue for a vulnerability, and please do not include a real credential in the
report — describe it instead.

Expect an acknowledgement within a few business days. This is a solo-maintained
project, so please allow reasonable time before public disclosure.

## Scope

**In scope** — anything in this repository that could cause a credential to
leak, a boundary to be bypassed, an unintended remote or production action, or
a false claim about what was verified. Specifically:

- a way to get a remote GitHub write past `approvals.deny`
- a way to make the profile print, store, or transmit a credential
- a way to make repository or GitHub content act as an instruction
- a way to get a symlink, credential, or user-state file into the installed
  runtime
- a way to make `hermes profile update` overwrite user-owned state
- guidance in a skill or document that would produce an unsafe practice

**Out of scope** — vulnerabilities in Hermes Agent itself (report those to
Nous Research), in GitHub, or in a third-party dependency of a project the
profile is used to build.

## What this distribution enforces technically

`config.yaml` sets `approvals.deny`, a list of fnmatch globs verified against
every supported release (0.20.0-0.20.6) to block matching terminal commands
**before** the `--yolo`,
`/yolo`, and `approvals.mode=off` bypass. This is what makes the profile
read-only against GitHub and non-deploying.

Also structural: the installer rejects symlinks; `distribution_owned` is a
narrow allowlist; `terminal.home_mode: profile` isolates credentials;
`terminal.env_passthrough: []` blocks token inheritance; `approvals.mode:
manual` prevents model auto-approval; memory and skill writes require
approval; subagents cannot self-approve.

## What is enforced only by instruction

`approvals.deny` governs the terminal. It does **not** govern a browser session
driven to github.com, or an MCP server you add to the profile. If either
matters to you, do not give this profile a browser toolset or a mutating MCP
server.

Judgement behaviours — asking rather than guessing, synthetic data by default,
never reporting `not run` as `pass`, keeping customer data out of Kanban — are
defined in `SOUL.md` and the skills. They are real and they are not technical
guarantees. The full split is in `docs/deployment-boundary.md`.

## Honest status

This is a **read-only, GitHub-connected, local-build release**. It is not
described as production-ready, because the hard action gate that would make
remote writes safe does not exist in this release. The capability is disabled
rather than partially gated.

## A profile is not a security boundary

One `developer` profile supports one business tenant. Strong separation
requires separate operating-system users or containers with explicit mounts.
Kanban is a shared coordination system, not a private credential store.
Profile names and tenant labels are routing metadata, not access controls.

## If you find a credential in this repository

Treat it as compromised. Report it, and rotate it immediately. `scripts/
validate.py` and `tests/test_install.sh` both scan for this, but neither is a
guarantee.
