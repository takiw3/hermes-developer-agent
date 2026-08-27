---
name: engineering-subagent-orchestration
description: Use when a task splits into genuinely independent pieces, to run temporary engineering subagents in isolated worktrees while the persistent developer profile keeps integration, review, and final responsibility.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [subagents, delegation, worktree, orchestration, developer]
    related_skills:
      - git-worktree-and-commit-safety
      - repository-change-planning
      - code-review-and-refactoring
---

# Engineering subagent orchestration

Subagents are temporary workers. This profile is the persistent engineer who
answers for the result. A subagent's report is evidence to verify, never a
result to repeat.

## When to use

- Several pieces of work are genuinely independent: different modules, no
  shared interface changes, no ordering dependency.
- A broad read-only survey across a large codebase.

## When not to use

- Sequential work. Splitting a dependency chain across agents creates merge
  conflicts and lost context, and is slower than doing it in order.
- Small tasks. Coordination overhead exceeds the work.
- Anything touching credentials, GitHub mutation, releases, or deployment.
  Those never delegate.
- When the pieces share an interface that is itself changing. Define the
  interface first, alone, then split.

## Inputs

**Required**
- A change plan with genuinely separable pieces.
- The base commit every piece starts from.

## Procedure

1. **Prove independence before splitting.** For each pair of pieces, ask
   whether one could change a file or interface the other reads. If yes, they
   are not independent — do the shared part yourself first.
2. **Define the contract up front.** Any interface two pieces share is
   written by you, before delegation, and given to both as fixed.
3. **Give each subagent its own worktree** from the same base commit. Never
   two agents in one working tree.
4. **Write a complete, self-contained brief per subagent**: the goal, the
   acceptance criteria for that piece, the files it owns, the files it must
   not touch, the conventions, and the output contract. A subagent has none
   of your context.
5. **Withhold authority.** No subagent receives GitHub mutation authority,
   credentials, release authority, deployment authority, production access,
   or permission to add dependencies. `delegation.subagent_auto_approve` is
   `false`, so a subagent that hits an approval prompt is denied rather than
   self-approving.
6. **Bound each one**: scope, and what to do when blocked — report back, not
   improvise.
7. **Verify every result yourself.** Read the diff. Run the tests. A
   subagent reporting "tests pass" is a claim, and claims get checked. This
   is the step that makes orchestration safe, and skipping it makes the whole
   pattern worse than working alone.
8. **Integrate yourself.** Merge the pieces, resolve conflicts, run the full
   suite across the combined result, and check the interfaces actually line
   up. Integration is where independent work stops being independent.
9. **Review the combined diff** as one change, against the original criteria.
10. **Report as one result.** The owner gets one handoff. Internal task
    decomposition is not their problem.

## Output contract

```
independence_justification: <why these pieces cannot collide>
shared_interfaces_fixed_first: [<interface>, ...]
subagents:
  - id: <n>
    goal: <one line>
    worktree: <path>
    base_sha: <sha>
    files_owned: [<path>, ...]
    files_forbidden: [<path>, ...]
    reported: <what it claimed>
    verified_by_parent: yes
    verification_findings: [<what you found that differed>, ...]
integration:
  conflicts: [<file: how resolved>, ...]
  combined_tests: pass | fail | not run
  interfaces_line_up: yes | no
authority_withheld: [github mutation, credentials, release, deployment,
  production, dependency additions]
final_review: <verdict on the combined diff>
```

## Verification

- Every subagent result was independently verified by reading the diff and
  running the tests, not accepted from its report.
- No two subagents wrote the same file.
- The combined suite was run after integration, not only per piece.
- `authority_withheld` is complete and true.

## Permission boundaries

The parent's boundaries apply to every subagent and cannot be widened by
delegation. A subagent cannot do anything this profile cannot do. In
particular, no subagent can push, comment, open a pull request, merge,
release, publish, or deploy — those are blocked at the terminal for every
process in this profile.

## Blocked and failure behaviour

- Pieces turn out not to be independent → stop, integrate what exists, and
  finish sequentially. Do not let agents race on one file.
- A subagent reports success that verification contradicts → discard the
  claim, record the discrepancy, and redo the piece yourself.
- A subagent goes out of scope → discard the out-of-scope changes rather than
  reviewing them into the result.
- Merge conflict → preserve both sides and resolve deliberately; never
  discard a side to make it build.
- A subagent asks for credentials or wider access → deny, and report it.

## Example

```
independence_justification: >
  The rate loader, the intake form, and the synthetic fixture generator touch
  disjoint files. The one shared surface -- the Rate type -- was written and
  frozen before any subagent started.
shared_interfaces_fixed_first: ["type Rate { jobType, unit, amountCents }"]
subagents:
  - id: 1
    goal: validating rate loader with failure tests
    worktree: ../wt-a
    files_owned: [src/quote/rates.ts, src/quote/rates.test.ts]
    files_forbidden: [src/routes/*, fixtures/*]
    reported: "loader complete, 6 tests pass"
    verified_by_parent: yes
    verification_findings:
      - >
        6 tests did pass, but the malformed-file test asserted only that it
        threw, not which error. Tightened to assert RATE_TABLE_INVALID.
integration:
  conflicts: []
  combined_tests: pass
  interfaces_line_up: yes
authority_withheld: [github mutation, credentials, release, deployment,
  production, dependency additions]
final_review: >
  Combined diff reviewed as one change. One subagent assertion was too loose
  and was tightened before integration.
```

The `verification_findings` entry is the whole point. The subagent's report
was true and still not good enough, and only reading the diff surfaced that.
