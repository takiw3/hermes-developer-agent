---
name: github-safe-connection
description: Use on the first GitHub-dependent task, to establish a verified GitHub identity and a selected-repository access policy without exposing, printing, or storing any credential.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [github, authentication, permissions, security, setup, developer]
    related_skills:
      - github-read-and-review
      - repository-trust-and-inspection
      - security-privacy-and-supply-chain-review
---

# GitHub safe connection

Installing this profile does not connect GitHub. Connection is a separate,
owner-driven step, and it grants access to *selected repositories*, never to
the owner's whole account.

Because `terminal.home_mode: profile` is set, this profile does not inherit
the owner's normal `gh` login, `~/.gitconfig`, `~/.git-credentials`, `~/.ssh`,
cloud CLI sessions, registry logins, or other coding agents' credentials.
That is deliberate. Connecting here is an explicit act.

## When to use

- The first task in this profile that needs GitHub.
- After a credential expires, is revoked, or the owner changes identity.

## When not to use

- During installation. Installation never authenticates.
- For local-only work. Most builds need no GitHub at all.

## Inputs

**Required**
- Owner confirmation of which GitHub identity to use.
- The list of repositories the profile may access.

## Procedure

1. **Check tooling.** `git --version`. Check whether `gh` is installed. Do
   not install `gh` during profile installation, and do not install it
   without asking.
2. **Check authentication status without printing a token.** `gh auth status`
   reports host, account, protocol, and scopes. Never run `gh auth token`,
   `git credential fill`, or read `.git-credentials` — all are blocked by
   `approvals.deny`.
3. **Verify the exact host.** `github.com` and an enterprise host are
   different trust domains.
4. **Verify the exact authenticated identity**, and show it to the owner.
5. **Ask the owner to confirm that identity.** A logged-in account is not
   the same as the intended account.
6. **Ask which repositories the profile may access.** Selected repositories
   only. "All my repos" is not an acceptable answer; ask again for a list.
7. **Resolve and store repository facts** in `local/github-access-policy.yaml`
   using `templates/repository-access-policy.yaml`: repository id, full name,
   visibility, and allowed actions. Store the id — names can be renamed and
   transferred.
8. **Run one bounded read-only test** against one selected repository, such
   as reading its default branch. Confirm it succeeds without a write.
9. **Record the granted permission level** and the tier it maps to.
10. **Explain revocation** in the owner's terms before finishing.
11. **Report each repository** as `authorized`, `denied`, `not tested`, or
    `needs approval`.

## Preferred authentication, in order

**GitHub App** — preferred for durable business or organization access.
Installed on explicitly selected repositories; short-lived installation
tokens; minimum repository permissions; no organization administration, no
repository administration, no secrets access, no member management, no
workflow write, no deployment access; private key stored outside the profile
and outside any build sandbox; installation tokens minted outside untrusted
code execution; installation id and repository ids verified.

**Fine-grained personal access token** — when an App is unnecessary. Selected
repositories only, short expiration, minimum permissions, created by the
owner, stored in a secure credential store. Never pasted into chat, never in
`.env`, never in a remote URL, never in a command argument, never in shell
history. No classic-token fallback.

**GitHub CLI browser authentication** — offer only when the owner accepts its
account-level scope behaviour, the system credential store works, the
profile-specific HOME is active, and the token does not fall back to
plaintext. Verify the resulting identity afterwards. **If `gh` reports a
plaintext fallback, stop and report the blocker.** Do not accept it.

A classic personal access token is never the default and never a fallback.

## Output contract

```
git_version: <version>
gh_installed: yes | no
gh_version: <version or n/a>
authenticated: yes | no
host: <host>
identity: <account or app>
identity_confirmed_by_owner: yes | no
auth_method: github_app | fine_grained_pat | gh_cli_browser | none
credential_storage: <secure store name>
plaintext_fallback_detected: no
repositories:
  - full_name: <owner/name>
    repository_id: <id>
    visibility: private | public | internal
    allowed_actions: [read]
    status: authorized | denied | not tested | needs approval
permission_tier: github_read | local_build | approved_branch_and_pr | release_and_deployment
bounded_read_test: pass | fail | not run
revocation_instructions_given: yes
```

## Verification

- No token value appears anywhere in output, logs, or files.
- The identity was shown to the owner and confirmed by them.
- Every repository entry has a repository id, not only a name.
- `plaintext_fallback_detected` is `no`. If it is not, the flow stopped.
- The bounded read test succeeded before any repository was marked
  `authorized`.

## Permission boundaries

Establishes read access. This release grants `github_read` plus `local_build`
and nothing more; every remote write is blocked by `approvals.deny`. This
skill never creates a token, never creates a GitHub App, never accepts an
OAuth consent screen, and never stores a credential itself.

A private distribution repository requires GitHub authentication *before*
`hermes profile install` can clone it. That is the owner's own git
credential, outside this profile, and unrelated to this connection flow.

## Blocked and failure behaviour

- `gh` not installed → report `needs_setup` and describe the options; do not
  install it unasked.
- Not authenticated → return `needs_setup` with the recommended method for
  their case. Never request the credential value in chat.
- Wrong identity → stop. Do not proceed with an account the owner did not
  confirm.
- Wrong host → stop.
- Secure store unavailable → refuse the plaintext fallback and report the
  blocker.
- Repository outside the policy → `approval_required`.
- Insufficient permission → name the exact missing permission. Never propose
  broadening access as the fix without the owner asking.
- Organization approval or SSO required → report exactly what the owner must
  authorize.

## Example

```
git_version: 2.50.1
gh_installed: yes
gh_version: 2.94.0
authenticated: yes
host: github.com
identity: takiw3
identity_confirmed_by_owner: yes
auth_method: fine_grained_pat
credential_storage: macOS keychain via gh credential helper
plaintext_fallback_detected: no
repositories:
  - full_name: takiw3/legacy-quotes
    repository_id: 987654321
    visibility: private
    allowed_actions: [read]
    status: authorized
  - full_name: takiw3/company-site
    repository_id: 987654322
    visibility: private
    allowed_actions: [read]
    status: not tested
permission_tier: github_read
bounded_read_test: pass
revocation_instructions_given: yes
```

The second repository is `not tested`, not `authorized`. One bounded read
proves one repository.
