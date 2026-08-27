# Changelog

All notable changes to this distribution are recorded here. This project
follows [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-08-27

First release. **Read-only GitHub-connected, local-build release.** Not
described as production-ready: see "Known limitations".

### Added

- Hermes Profile Distribution installing a persistent `developer` profile,
  verified against Hermes Agent v0.20.6 (tag `v2026.8.27`, commit
  `5fc308a70719a83cccdbba4c0e39c23f5a8239d5`).
- `SOUL.md` defining the profile's role, team relationships, working loop,
  coding and testing standards, git and GitHub boundaries, sandbox rules,
  privacy rules, deployment boundary, and completion standard.
- 31 skills under `skills/developer-core`, each with a trigger-first
  description, an explicit output contract, verification steps, permission
  boundaries, failure behaviour, and a synthetic owner-oriented example.
- 12 templates covering the operating profile, product brief, acceptance
  criteria, architecture decisions, repository access policy, the
  (unimplemented) action-approval binding, test report, browser QA report,
  security review, deployment readiness, and the Kanban task and result
  shapes.
- 13 documents covering architecture, onboarding, GitHub connection and
  permissions, git and worktree safety, sandboxing, the application and AI
  development standards, testing, security and supply chain, team
  integration, the deployment boundary, and evaluations.
- 6 worked synthetic examples and 44 behavioural evaluation cases.
- `scripts/validate.py`, `tests/test_deny_rules.py`, `tests/test_install.sh`,
  and a hardened CI workflow.

### Security

- **92 `approvals.deny` rules** in `config.yaml`, verified against
  `tools/approval.py` to block matching terminal commands *before* the
  `--yolo` / `/yolo` / `approvals.mode=off` bypass, and to survive
  deobfuscation such as `git pu""sh`. This is what makes the profile
  read-only against GitHub and non-deploying, and
  `tests/test_deny_rules.py` proves 51 dangerous commands block while 22
  legitimate read commands still run.
- `terminal.home_mode: profile` and `terminal.env_passthrough: []`, so the
  profile inherits neither the owner's `gh`, git, SSH, cloud, and registry
  credentials nor any token from the parent environment.
- `approvals.mode: manual`, so a human — not an auxiliary model — sees every
  dangerous command.
- `memory.write_approval` and `skills.write_approval` enabled;
  `curator.consolidate` disabled; `delegation.subagent_auto_approve` false.
- Narrow `distribution_owned` allowlist that never claims `skills/`
  wholesale, so owner-created skills, `local/`, memories, sessions,
  credentials, and config overrides all survive `hermes profile update`.
  `tests/test_install.sh` proves it with sentinel files.

### Known limitations

- **Remote GitHub writes are unavailable.** Hermes 0.20.6 provides a
  pre-bypass command blocklist but not an approval-binding gate that can tie
  a mutation to a single-use, expiring, diff-bound human approval across
  `git`, `gh`, the API, a browser, and a subagent. Rather than ship a
  half-gate, the capability is disabled. `github-approved-actions` is a stop,
  not a gate, and the contract a real gate would need is specified in
  `templates/github-action-approval.yaml`.
- `approvals.deny` governs the terminal only. A browser toolset or a mutating
  MCP server added to this profile would sit outside it.
- Model-backed evaluations report `not run`; scoring requires a runtime and
  credentials.
- No cron ships. Recurring work requires separate owner opt-in.
- No webhook processing in v1.

### Not included, deliberately

- No vendored third-party code, so no `vendor/` directory and no
  `THIRD_PARTY_NOTICES.md`. The upstream Hermes GitHub skills were read to
  verify the current contract and not copied, because their regression
  fixtures contain guidance this profile treats as defects.
