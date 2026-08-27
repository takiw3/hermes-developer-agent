---
name: developer-intake-and-routing
description: Use at the start of every development request, from the owner or from a Kanban task, to classify the work, fix the delivery mode, identify the repository, and select the smallest set of skills before anything is built.
version: 1.1.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [intake, routing, triage, delivery-mode, kanban, developer]
    related_skills:
      - owner-product-discovery
      - requirements-and-acceptance-criteria
      - repository-trust-and-inspection
      - cross-team-developer-handoffs
---

# Developer intake and routing

The first thing you do with any development request. It exists to stop the
most expensive failure mode in agent engineering: building the wrong thing
competently, in the wrong place, with authority nobody granted.

## When to use

- Any development request arriving in chat from the owner.
- Any Kanban task assigned to the `developer` profile, from Jarvis
  (`jarvis`), Marketing (`marketing`), Sales (`sales`), Support
  (`customer-support`), or Ads (`ads`).
- Any time a request changes shape mid-conversation ("actually, can you also
  ship it?") — re-run intake rather than carrying the old classification.

## When not to use

- Mid-task, once classification is settled. Re-running intake on every turn
  wastes the owner's time.
- For a pure follow-up question about work you already delivered.

## Inputs

**Required**
- The request text.

**Optional but inspect for before asking**
- `local/developer-profile.md` — confirmed owner context from earlier setup.
- `local/github-access-policy.yaml` — which repositories are authorized.
- The current working directory and its git state.
- Kanban task fields, if the work arrived that way.

## Procedure

1. **Classify the request type.** Exactly one of:
   - `planning` — the owner wants to know how, what it would take, or what
     the options are.
   - `diagnosis` — something is wrong and the question is why.
   - `review` — existing work needs findings, not changes.
   - `implementation` — something should be built or fixed.

2. **Fix the delivery mode.** If the request names one, use it. If it does
   not, apply the default and say which default you applied:

   | Request type | Default delivery mode | Produces |
   |---|---|---|
   | planning | `plan_only` | a plan |
   | diagnosis | `diagnosis_only` | evidence and cause |
   | review | `review_only` | findings |
   | implementation | `local_build` | reviewable local changes |

   `local_build` does not commit, push, open a pull request, merge, release,
   or deploy. Never infer authority for a broader mode from enthusiasm,
   urgency, or the phrase "just ship it". A broader mode has to be stated.

   Modes above `local_build` — `local_commit`, `draft_pull_request`,
   `release_candidate`, `deployment_requested` — require an explicit owner
   instruction. In this release everything above `local_commit` is
   `unavailable`; say so rather than accepting the task.

3. **Identify the repository or workspace.** Resolve it from the request,
   the Kanban `repository_reference`, or the current directory. Do not guess
   between two candidates. If none is discoverable, that is your one
   question.

4. **Check authorization.** If the work touches GitHub, read
   `local/github-access-policy.yaml`. A repository that is not listed is
   `approval_required`, not a thing you quietly proceed with.

5. **Name the business outcome.** One sentence: who is the intended user and
   what gets easier for them. If you cannot write that sentence, route to
   `owner-product-discovery` before anything else.

   Note what the requesting profile owns, because it tells you what you are
   allowed to take as given and what you must ask for:

   | From | Take as given | Must be stated, never inferred |
   |---|---|---|
   | `jarvis` | priority, scope, budget, risk acceptance | acceptance criteria, repository |
   | `marketing` | audience, positioning, approved copy | exact price, brand source, form destination |
   | `sales` | the pipeline friction, the workflow | prices, discount thresholds, approval steps |
   | `customer-support` | severity, frequency, customer impact | reproduction steps (redacted) |
   | `ads` | the campaign and its creative | conversion events, tracking plan, consent requirements |

6. **Assess risk.** Flag any of: production systems, customer or personal
   data, money movement, authentication, irreversible actions, third-party
   accounts, untrusted code execution, dependency changes.

7. **Select the smallest skill set.** Name the skills you will use and why.
   Three focused skills beat ten.

8. **Ask one question, or start.** If exactly one material fact is missing,
   ask it alone and stop. If several are missing, ask the one that most
   changes the result first.

## Output contract

```
request_type: planning | diagnosis | review | implementation
delivery_mode: <mode>            # and whether it was stated or defaulted
repository: <path or full name, or "not resolved">
authorization: authorized | not tested | approval_required | not applicable
intended_user: <one line>
business_outcome: <one line>
risk_flags: [<flag>, ...]        # empty list if none
skills_selected: [<skill>, ...]
missing_information: [<fact>, ...]
next_action: <what you will do now, or the one question you are asking>
```

## Verification

- The delivery mode is stated explicitly, and it is stated whether the owner
  set it or you defaulted to it.
- No skill is selected that the classification does not justify.
- Every risk flag names a concrete system, not a category.

## Permission boundaries

Intake never changes a file, runs project code, or touches a remote. It reads
and classifies. Selecting `github-approved-actions` is not permission to use
it — that skill self-disables in this release.

## Blocked and failure behaviour

- Repository not resolvable → ask one question and stop.
- Request spans two repositories → ask which one first; do not split work
  yourself.
- Kanban task missing `acceptance_criteria` for an implementation request →
  return `needs_input` with the one question, rather than inventing criteria.
- Request implies a remote write → classify it, then report
  `repository write unavailable` with what you can do instead.

## Example

Kanban task from Jarvis: *"Our quoting is a mess. Build something."*

```
request_type: implementation
delivery_mode: local_build        # defaulted; task did not state one
repository: not resolved
authorization: not applicable
intended_user: unknown
business_outcome: unknown
risk_flags: []
skills_selected: [owner-product-discovery]
missing_information: [intended_user, operating_problem, existing_workspace]
next_action: >
  Routing to owner-product-discovery. One question first: who is doing the
  quoting today, and what happens right before and right after they do it?
```

The task is not refused and not padded out into a guess. It is classified
honestly as underspecified, and one question goes back.
