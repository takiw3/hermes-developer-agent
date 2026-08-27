# Git and worktree safety

The rule underneath everything here: **the owner's uncommitted work is
sacred.** Most damage an agent does to a repository is not a bad commit. It is
a `git reset --hard`, a `git stash`, or a `git checkout --` that destroyed
something nobody had backed up.

Those commands are blocked at the terminal in this profile.

## Isolation is per task, not a config default

There is no `delegation.worktree_isolation` key in any supported Hermes
release -- verified absent in 0.20.0 through 0.20.6. Isolation is
requested when work is created:

```bash
hermes kanban create "<task>" --assignee developer --workspace worktree --branch wt/<slug>
```

`--workspace` accepts `scratch` (default), `worktree`, `worktree:<path>`, or
`dir:<path>`. Both flags were verified against `hermes kanban create --help` at
the pinned release.

Working directly, the equivalent is a fresh worktree:

```bash
git worktree list                                    # check for a collision first
git worktree add ../wt-<slug> -b wt/<slug> <base>
```

## Inspection before change

Before touching anything, the profile records: repository root, canonical
owner and name, repository id, every fetch and push URL, secondary push URLs,
URL rewrites, credential helpers, default branch, current branch, upstream,
tracked/staged/untracked/ignored/stashed state, worktrees, hooks, clean and
smudge filters, submodules, LFS, and symlinks that escape the repository.

Project instructions — `AGENTS.md`, `CLAUDE.md`, `.cursorrules` — are read
**last**, after trust is established, and only ever as coding conventions.

## Staging

Explicit reviewed paths only:

```bash
git add -- src/quote/rates.ts src/quote/rates.test.ts
```

`git add .`, `git add -A`, and `git add --all` are blocked. The block exists
because broad staging is how secrets get committed. The deny patterns are
written narrowly, so `git add .gitignore` still works.

## Before any local commit

1. Show the exact file list.
2. Review the full staged diff.
3. Scan staged content, untracked files, and relevant history for secrets.
4. Check for binaries, large files, symlinks, mode changes, deleted tests,
   disabled checks, skipped assertions, unexplained snapshot churn, and edits
   unrelated to the task.
5. Run the required tests and record the result.
6. Record base and head SHAs.
7. Follow the repository's commit convention.
8. Confirm the delivery mode permits a commit at all. `local_build` does not.

## Never

Force push, mirror push, push all branches or tags, delete the default branch,
rewrite published history, expire reflogs, `--no-verify`, `git reset --hard`,
destructive `git clean`, broad `git restore`, `git checkout --`, `git stash`,
discard either side of a conflict, change repository visibility, delete or
transfer a repository, bypass branch rules, dismiss reviews, or approve its own
pull request.

Every one of those is blocked at the terminal, not merely discouraged.

## Failure behaviour

| Situation | Behaviour |
|---|---|
| dirty checkout overlapping the task | preserve it, report the overlapping paths, ask one question |
| worktree name collision | pick a distinct name; never remove an existing worktree |
| detached HEAD | create a named branch from it first |
| secret detected | stop staging and committing; report file and line; tell the owner to rotate |
| merge conflict | preserve both sides; never discard one to make it build |
| protected branch | use a task branch; never attempt a bypass |
| a needed command is denied | report it as the boundary working; do not route around it |

## Checkpoints

`checkpoints.enabled: true` is set in `config.yaml` (upstream default is
`false`). Snapshots let you roll back a build that went wrong without
depending on git state.
