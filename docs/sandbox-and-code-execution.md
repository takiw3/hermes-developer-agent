# Sandbox and code execution

**Reading code is not authority to execute it.** A repository can run code when
you install dependencies, when you check out a file, when you commit, and when
you build.

## Inspect before running

Before installing or running any project:

1. manifests
2. lockfiles
3. lifecycle scripts — `preinstall`, `install`, `postinstall`, `prepare`
4. Makefiles and task runners
5. Dockerfiles
6. CI workflows
7. git hooks and clean/smudge filters
8. dependency sources
9. then explain any material execution risk, before running the thing that
   would trigger it

Suppress lifecycle scripts on first inspection where the package manager
supports it (`npm install --ignore-scripts`, `pnpm install --ignore-scripts`).

## Sandbox requirements

Untrusted builds, tests, generators, migrations, linters, and package scripts
run in an ephemeral non-root container or VM with:

- dropped capabilities
- no privilege escalation
- CPU, memory, disk, and process limits
- timeouts
- a read-only base filesystem where practical
- approved registry access only
- network disabled during tests where practical

## What the sandbox never receives

GitHub tokens, SSH agents, SSH keys, the real `HOME`, cloud credentials,
production credentials, package-publishing tokens, signing keys, the Docker
socket, cloud metadata access, production volumes, sibling repositories, or
host credential stores.

Mount only the isolated task worktree when a writable mount is needed. **Never
mount the owner's original checkout writable.**

## Never

`curl | sh`, unpinned `npx`, unpinned `uvx`, unverified binaries, mutable git
dependency references (a branch or tag rather than a commit), global package
installation, or an arbitrary downloaded executable.

`curl … | sh` and `curl … | bash` are blocked at the terminal.

## What `home_mode: profile` actually does

It points host subprocesses at the profile's `HERMES_HOME` instead of the
owner's real `HOME`, so the profile does not inherit the owner's `gh` login,
git config, git credentials, SSH keys, cloud CLI sessions, registry logins, or
other coding agents' authentication.

**It is containment, not a tenant boundary.** Processes still run as one
operating system user with that user's full filesystem access. A process that
walks upward out of the profile directory is not stopped by this setting.

## The tenancy statement

- One `developer` profile supports **one business tenant**.
- Strong separation requires **separate operating system users or containers
  with explicit mounts**. A profile is not an operating-system security
  boundary.
- **Kanban is a shared coordination system, not a private credential store.**
  Anything written there should survive being read by every profile.
- **Profile names and tenant labels are routing metadata, not access
  controls.** Naming a task for one profile does not restrict who can read it.

## No sandbox available

Ask one question before executing untrusted project code, and state explicitly
what you could not verify. Do not run it and mention the risk afterwards.

## No active recurring work

This distribution ships **no cron jobs**. Dependency scanning, CI monitoring,
uptime monitoring, recurring builds, and deployment watchers each require
separate, explicit owner opt-in. The
`weekly-product-and-engineering-review` skill is manual and never schedules
itself.

## Webhooks

Not shipped in v1. If webhook processing is ever added, it must verify the
GitHub signature, the delivery id, a repository allowlist, an event allowlist,
timestamp freshness, replay state, and sender permissions before acting on
anything.
