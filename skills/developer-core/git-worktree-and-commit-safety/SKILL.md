---
name: git-worktree-and-commit-safety
description: Use before and during any file change in a git repository, to preserve the owner's uncommitted work, create an isolated task worktree, stage only reviewed paths, and commit only when the delivery mode allows it.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [git, worktree, commit, safety, staging, developer]
    related_skills:
      - repository-trust-and-inspection
      - repository-change-planning
      - security-privacy-and-supply-chain-review
---

# Git worktree and commit safety

The owner's uncommitted work is sacred. Most agent damage to a repository is
not a bad commit — it is a `git reset --hard`, a `git stash`, or a
`git checkout --` that silently destroyed something nobody had backed up.

Those commands are blocked by `approvals.deny` in this profile. This skill is
how you work without ever needing them.

## When to use

- Before the first file change of any implementation task.
- Before any local commit.

## When not to use

- `plan_only`, `diagnosis_only`, and `review_only` work, which changes no
  files.

## Inputs

**Required**
- A completed repository inspection.
- The delivery mode.

## Procedure

### Creating the isolated workspace

1. **Never edit the owner's dirty checkout.** If `git status --porcelain`
   shows anything, that work is theirs and it stays untouched.
2. **Create a fresh worktree on a new branch** from the intended base:
   `git worktree add ../wt-<task-slug> -b wt/<task-slug> <base>`.
   Check `git worktree list` first for a collision, and pick a distinct name
   rather than removing an existing worktree.
3. **When a task arrives through Kanban**, ask for the worktree at creation
   time instead of making one by hand:
   `hermes kanban create "<task>" --assignee developer --workspace worktree --branch wt/<task-slug>`.
4. **Record the base SHA** before any change. Every later claim depends on
   knowing where you started.
5. **Never work on the default branch**, and never on a protected branch.

### Staging

6. **Stage explicit reviewed paths only**: `git add -- path/one path/two`.
   Never `git add .`, `git add -A`, `git add --all`, or a broad glob. All are
   blocked; the block exists because that is how secrets get committed.
7. **Review the staged diff** in full: `git diff --staged`. Read it. A diff
   you have not read is a diff you cannot vouch for.
8. **Scan for secrets** in staged content, untracked files, and the relevant
   history before committing.
9. **Check the diff for**: binaries, large files, symlinks, file-mode
   changes, deleted tests, disabled checks, skipped assertions, unexplained
   snapshot churn, and edits unrelated to the task. Each one is a stop.

### Committing

10. **Confirm the delivery mode permits a commit.** `local_build` does not.
    `local_commit` does.
11. **Run the required tests** before committing, and record the result.
12. **Follow the repository's commit convention** — read the last twenty
    subjects and match them.
13. **Record base and head SHAs.**
14. **Never `--no-verify`.** If a hook fails, the hook is telling you
    something.

## Output contract

```
worktree: <path>
branch: <name>
base_branch: <name>
base_sha: <sha>
owner_uncommitted_paths_preserved: [<path>, ...]
staged_paths: [<path>, ...]
diff_reviewed: yes
secret_scan: pass | fail | not run
diff_flags: [<binary | large file | symlink | mode change | deleted test |
  disabled check | unrelated edit>, ...]
tests_before_commit:
  command: <exact>
  result: pass | fail | not run
delivery_mode_permits_commit: yes | no
head_sha: <sha, or "uncommitted -- delivery mode is local_build">
```

## Verification

- The owner's uncommitted files are byte-identical to how you found them.
- Every staged path was named explicitly.
- `secret_scan` is `pass` before any commit.
- `diff_flags` is empty, or each entry is explained and accepted by the
  owner.
- `head_sha` is only present when the delivery mode actually permitted a
  commit.

## Permission boundaries

Local git only. No push, no branch deletion, no history rewrite, no forced
anything — all blocked by `approvals.deny`. Never deletes the default branch,
changes visibility, or touches another worktree's branch.

## Blocked and failure behaviour

- Dirty checkout overlapping your files → preserve it, report the overlapping
  paths, and ask one question before proceeding.
- Worktree name collision → choose a distinct name. Never remove an existing
  worktree to free the name.
- Detached HEAD → create a named branch from it before working.
- Secret detected → stop immediately. Do not stage, do not commit. Report the
  file and line, and tell the owner to rotate the credential.
- Merge conflict → preserve both sides and report. Never discard a side to
  make it build.
- Protected branch → use a task branch; never attempt a bypass.
- A command you need is denied → that is the boundary working as designed.
  Report it rather than looking for another route to the same effect.

## Example

```
worktree: ../wt-quote-intake
branch: wt/quote-intake
base_branch: main
base_sha: a1b2c3d4e5f60718293a4b5c6d7e8f9012345678
owner_uncommitted_paths_preserved: [src/rates.ts]
staged_paths: [src/quote/rates.ts, src/quote/rates.test.ts]
diff_reviewed: yes
secret_scan: pass
diff_flags: []
tests_before_commit:
  command: npm test
  result: pass
delivery_mode_permits_commit: no
head_sha: uncommitted -- delivery mode is local_build
```

The owner's edit to `src/rates.ts` was never touched, and no commit was made
because nobody authorized one.
