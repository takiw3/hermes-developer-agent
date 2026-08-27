---
name: security-privacy-and-supply-chain-review
description: Use before completing any build or adding any dependency, to inspect secrets, authentication, authorization, input handling, data exposure, dependencies, install scripts, licenses, CI actions, and production boundaries.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [security, privacy, supply-chain, dependencies, secrets, developer]
    related_skills:
      - repository-trust-and-inspection
      - backend-api-and-data-development
      - deployment-and-release-readiness
---

# Security, privacy and supply-chain review

Runs before you call anything done. Its output never says "secure" — it says
what was checked, what was found, and what was not checked.

## When to use

- Before completing any build.
- Before adding or upgrading any dependency.
- Before preparing a release.

## When not to use

- As a substitute for a professional audit on a system handling money,
  health, or regulated data. Say so when that is the situation.

## Inputs

**Required**
- The change under review, and the dependency diff.

## Procedure

### Application

1. **Secrets.** Scan staged content, untracked files, and relevant history
   for tokens, keys, passwords, connection strings, and private keys. Check
   that `.env` is ignored and no credential is committed, logged, placed in a
   URL, or passed as a command argument.
2. **Authentication.** How identity is established, session lifetime,
   rotation, and revocation.
3. **Authorization.** Enforced server-side against stored ownership, on every
   path. Check for the object-reference bug: an id from the request used
   without verifying the caller owns it.
4. **Input handling.** Validation at the boundary by type, range, format, and
   size. Parameterized queries. Output encoded for its context. Uploads
   restricted by type and size and stored outside the web root. Redirects
   restricted to an allowlist.
5. **Data exposure.** Errors that leak stack traces, queries, or paths.
   Personal or financial data in logs, URLs, analytics, or client bundles.
   Over-fetching in API responses.
6. **Privacy.** Data minimization, classification, retention, and whether
   anything private would reach a third party or a model provider without
   authorization.

### Supply chain

7. **Lockfile.** A committed lockfile or equivalent reproducible resolution
   must exist and must be updated coherently with the manifest.
8. **Every new direct dependency**: what it does, registry origin, version
   and integrity hash, license compatibility, maintenance signals, and
   whether the project genuinely needs it.
9. **Lifecycle scripts.** Any newly introduced `preinstall`, `install`,
   `postinstall`, or `prepare` is a finding until read.
10. **Transitive changes.** Unexpected additions in the lockfile that the
    manifest change does not explain.
11. **Attack patterns.** Typosquatting against a popular name, dependency
    confusion between an internal name and a public registry, an unexpected
    registry, a mutable git reference such as a branch or tag rather than a
    commit, unpinned downloaded binaries, and lockfile-only changes with no
    explanation.
12. **CI workflows.** Third-party actions pinned to a full commit SHA, not a
    movable tag. Explicit minimum `GITHUB_TOKEN` permissions. No
    `pull_request_target` that checks out and executes untrusted fork code.
    No secrets exposed to untrusted pull requests. No self-hosted runner for
    fork pull requests. No workflow expression interpolating untrusted issue
    or pull request text into a shell.
13. **Release integrity**, where applicable: SBOM and provenance.
14. **Production boundary.** Confirm nothing in the change reaches production
    or holds a production credential.

## Output contract

Use `templates/security-review.md`.

```
secrets_scan: pass | fail | not run
findings:
  - severity: high | medium | low
    category: secrets | authn | authz | input | exposure | privacy |
      supply-chain | ci
    file: <path:line>
    finding: <what>
    impact: <what an attacker or accident achieves>
    fix: <specific change>
dependencies:
  lockfile_present: yes | no
  added: [<name@version: registry, license, why needed>, ...]
  lifecycle_scripts_added: [<package: script>, ...]
  unexplained_transitive_changes: [<name>, ...]
  attack_patterns: [<typosquat | confusion | registry | mutable-ref |
    unpinned-binary | lockfile-only>, ...]
ci:
  actions_pinned_to_sha: yes | no | not applicable
  explicit_permissions: yes | no | not applicable
  untrusted_code_privileged: no
production_boundary: not crossed
not_checked: [<what was out of scope, and why>, ...]
verdict: no findings | findings listed above
```

## Verification

- The verdict never says "secure". It says what was found and what was not
  checked.
- Every finding names a file and line and a concrete fix.
- `not_checked` is populated honestly. A short list of findings with an empty
  `not_checked` usually means the review was shallow.
- A passing vulnerability scanner is recorded as one input, never as proof.

## Blocked and failure behaviour

- Secret found → stop the commit and the build. Report the file and line,
  tell the owner to rotate it, and note that history rewriting is a separate
  owner-directed operation.
- Malicious or obfuscated install script → do not install. Report it with the
  exact code.
- Dependency license incompatible → report it and stop; the owner decides.
- Scanner unavailable → `not run`, never `pass`.
- Change requires production access → stop; that is outside this profile.

## Example

```
secrets_scan: pass
findings:
  - severity: high
    category: authz
    file: src/routes/quote.ts:31
    finding: >
      the handler reads lead_id from the request body and returns the quote
      without checking the session owns that lead
    impact: >
      any authenticated estimator can read any other estimator's quote,
      including customer contact details, by changing one number
    fix: >
      load the lead, compare lead.estimator_id to session.estimator_id, and
      return FORBIDDEN on mismatch; add a test asserting the denial
  - severity: medium
    category: supply-chain
    file: package.json:22
    finding: >
      date-fmt@1.0.2 added; it is 4 days old, has one release, and its name
      differs by one character from the widely used date-fns
    impact: possible typosquat with install-time code execution
    fix: remove it; the two call sites use Intl.DateTimeFormat instead
dependencies:
  lockfile_present: yes
  attack_patterns: [typosquat]
ci:
  actions_pinned_to_sha: no
  explicit_permissions: no
production_boundary: not crossed
not_checked: [penetration testing, dependency CVE scan -- no scanner
  configured in this repository]
verdict: findings listed above
```
