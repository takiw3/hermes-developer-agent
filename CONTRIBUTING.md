# Contributing

## Before you change anything

```bash
python3 scripts/validate.py
python3 tests/test_deny_rules.py
bash tests/test_install.sh
```

All three run in CI. The last two skip cleanly without a local Hermes install.

## The rules this repository holds itself to

**Never invent a Hermes contract.** Every manifest field, config key, CLI flag,
and behaviour in this repository was verified by reading the tagged source of
each supported release — 0.20.0 through 0.20.6, authored against v0.20.6
(tag `v2026.8.27`, commit `5fc308a70719a83cccdbba4c0e39c23f5a8239d5`).

If you add a config key, verify it in `hermes_cli/config_defaults.py` at the
**oldest** supported release, not just the newest, and say so in a comment. A
key that exists only in the newest release silently breaks the declared floor.
A plausible key that exists nowhere is worse than no key.

Read old releases with `git show <commit>:<path>` rather than checking out a
different commit — the Hermes repository you are reading is usually the user's
live install, and checking it out breaks it.

**Never widen a boundary quietly.** Removing a line from `approvals.deny`
removes a technical block. Do not do it to make a workflow convenient. See
`docs/github-permissions.md` for what re-enabling writes would actually
require.

**`not run` is never `pass`.** This applies to the repository's own tests as
much as to the profile's reports.

**No unsafe guidance, even as an example.** `scripts/validate.py` fails the
build on `git add .`, `git add -A`, `--no-verify`, tokenized remote URLs,
plaintext credential storage, `curl | sh`, and `git reset --hard` appearing as
usage. A short allowlist covers documents that name these patterns in order to
forbid them.

**Synthetic data only.** No real customer, price, credential, repository, or
business detail in examples, evals, or fixtures.

**The community link appears exactly once, in the README.** Validation fails
if it appears anywhere else — including in a skill, a template, a doc, a
commit message, or anything the profile would produce.

## Adding a skill

1. Create `skills/developer-core/<name>/SKILL.md`.
2. Frontmatter starts at byte zero, with `name` (matching the directory,
   lowercase kebab-case and unique), a trigger-first `description` beginning
   with "Use when…", `version`, `author`, `license: MIT`, and
   `metadata.hermes.tags` / `related_skills`.
3. Include every required section: When to use, When not to use, Inputs,
   Procedure, Output contract, Verification, Permission boundaries, Blocked
   and failure behaviour, Example.
4. The example must be synthetic and owner-oriented.
5. Every `related_skills` entry must reference a skill that exists.
6. Update the skill count in `README.md`, `docs/architecture.md`, and
   `tests/test_install.sh`.

## Changing config.yaml

Verify the key exists at the pinned commit, add a comment recording where you
verified it, and add a `tests/test_deny_rules.py` case if it touches
`approvals.deny`.

## Vendoring third-party code

This repository vendors nothing, which is why there is no `vendor/` directory
and no `THIRD_PARTY_NOTICES.md`. If that changes, the copied work must be
pinned to an exact tag and commit, keep its authorship and license, be
recorded with checksums in `THIRD_PARTY_NOTICES.md`, have every local change
documented and every command audited, gain an upstream-drift check, and be
tested as installed. It must never be described as an unchanged official
skill.

Note in particular that the upstream Hermes GitHub skills were read for
contract verification and deliberately **not** copied — their regression
fixtures contain guidance this profile treats as defects. See
`docs/security-and-supply-chain.md`.

## Versioning

Semantic versioning. Update `distribution.yaml`, every affected `SKILL.md`
version, and `CHANGELOG.md` together.

- **patch** — wording, documentation, a test
- **minor** — a new skill, a new template, a new deny rule
- **major** — a changed output contract, a removed skill, or any widening of
  what the profile is permitted to do

## Licensing

MIT, copyright TakiGPT AI Inc. The MIT license does not require a fork to keep
any promotional content, and this repository does not claim otherwise.
