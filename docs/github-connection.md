# Connecting GitHub

**Installation never authenticates GitHub.** Connection is a separate,
owner-driven step, and it grants access to *selected repositories*, never to
the whole account.

## Why the profile cannot see your existing login

`config.yaml` sets `terminal.home_mode: profile`. Verified in every supported
Hermes release (0.20.0-0.20.6),
this points subprocesses at the profile's own `HERMES_HOME` instead of your
real `HOME`. The profile therefore does not inherit:

- your `gh` CLI login
- `~/.gitconfig`
- `~/.git-credentials`
- `~/.ssh` keys and config
- cloud CLI sessions (AWS, GCP, Azure)
- npm, PyPI, and other registry logins
- other coding agents' authentication

`terminal.env_passthrough: []` closes the other door: no `GITHUB_TOKEN`,
`GH_TOKEN`, or `AWS_*` variable is forwarded in from the parent environment.

This is intentional. Connecting is an explicit act, and its scope is visible.

## What you get after connecting

Read access to the repositories you name. Nothing more. Every remote write is
blocked at the terminal by `approvals.deny`. See `docs/deployment-boundary.md`.

## The flow

Ask the profile to do anything that needs GitHub, and the
`github-safe-connection` skill runs:

1. Checks `git --version` and whether `gh` is installed. It does **not**
   install `gh` for you.
2. Checks authentication **without printing a token**. `gh auth token`,
   `git credential fill`, and reading `.git-credentials` are all blocked.
3. Verifies the exact host — `github.com` and an enterprise host are different
   trust domains.
4. Verifies the exact authenticated identity and shows it to you.
5. Asks you to confirm that identity is the one you intended.
6. Asks which repositories the profile may access. "All of them" is not
   accepted; it asks again for a list.
7. Records repository **ids**, full names, visibility, and allowed actions in
   `local/github-access-policy.yaml`. Ids, because names can be renamed and
   transferred.
8. Runs one bounded read-only test against one repository.
9. Records the permission level.
10. Explains how to revoke.
11. Reports each repository as `authorized`, `denied`, `not tested`, or
    `needs approval`.

A repository is `authorized` only after a bounded read actually succeeded
against it. One test proves one repository.

## Choose an authentication method

### 1. GitHub App — preferred for a business

Best for durable organization access, because the token is short-lived and the
installation is scoped to repositories you pick.

Requirements this profile expects:

- installed on explicitly selected repositories
- short-lived installation tokens
- minimum repository permissions
- no organization administration
- no repository administration
- no secrets access
- no member management
- no workflow write by default
- no deployment access by default
- private key stored outside the profile and outside any build sandbox
- installation tokens minted outside untrusted code execution
- installation id and repository ids verified

### 2. Fine-grained personal access token

Fine when an App is more machinery than the job needs.

- selected repositories only
- short expiration
- minimum permissions
- created by you
- stored in a secure credential store

Never paste it into chat. Never put it in `.env`, a remote URL, a command
argument, or shell history. **A classic personal access token is never the
default and never a fallback** — its scopes are account-wide and it does not
expire by default.

### 3. GitHub CLI browser authentication

Offer this only if you accept that `gh` tokens carry account-level scope
behaviour rather than per-repository scope.

Conditions:

- the system credential store works
- the profile-specific `HOME` is active
- the token does **not** fall back to plaintext storage
- the resulting identity is verified afterwards

**If `gh` reports a plaintext fallback, the flow stops.** The profile will not
accept plaintext credential storage as a workaround, and it will tell you that
is why it stopped.

## Installing from a private distribution repository

If you make this repository private, `hermes profile install` needs your own
git credentials to clone it — before the profile exists. That is your normal
git authentication, entirely outside this profile, and unrelated to the
connection flow above.

## Revoking

- **GitHub App** — uninstall the app from the repository or organization, or
  remove individual repositories from its installation.
- **Fine-grained token** — delete it under Settings → Developer settings →
  Personal access tokens → Fine-grained tokens.
- **gh CLI** — `gh auth logout` in your own shell. The profile cannot run it;
  it is blocked.

After revoking, delete `local/github-access-policy.yaml` in the profile so the
recorded policy does not outlive the access it describes.

## If something is wrong

| Situation | What the profile does |
|---|---|
| `gh` not installed | reports `needs_setup`; does not install it |
| not authenticated | reports `GitHub not configured` |
| wrong identity | stops |
| wrong host | stops |
| plaintext fallback detected | stops and reports the blocker |
| repository not in the policy | `approval_required` |
| insufficient permission | names the exact missing permission, and does not propose broadening access |
| SSO or org approval required | reports exactly what you must authorize |
| rate limited | reports it and preserves the last confirmed state |
