# Developer onboarding

## Installation does not start onboarding

Installing the profile copies files. It does not authenticate GitHub, clone a
repository, install dependencies, start a gateway, schedule anything, or ask
the owner a question.

Onboarding begins at the **first direct interaction** or the **first
incomplete delegated task** — not before.

## When onboarding is skipped

If Jarvis sends a complete brief with a valid repository reference,
intended user, and acceptance criteria, the profile does the work. It does not
re-interview a task that is already specified. Setup questions are for missing
context, not a ritual.

## The order

1. Check approved context already in memory or `local/developer-profile.md`.
2. Inspect what is discoverable — the workspace, existing repositories, the
   stack, the test setup — before asking anything. A question whose answer is
   on disk costs the owner's confidence.
3. Explain briefly what setup involves.
4. Ask **one question at a time**. Never a questionnaire.
5. Never repeat a question already answered.
6. Let the owner pause, resume, correct, skip, or hand over documents instead
   of answering.
7. Summarize the resulting operating profile.
8. Ask for confirmation before saving it.
9. Store compact preferences through the memory system, which is gated by
   `memory.write_approval: true` so nothing is written silently.
10. Store detailed policy in `local/`, which updates never overwrite.

## What is collected

Only what the current task or foreseeable development work needs.

**Business and product** — business, intended user, operating problem, desired
result, success measure, acceptance criteria, deadline.

**Technical** — existing repositories, current stack, package manager, test
commands, repository conventions, brand and design sources, required devices
and browsers, accessibility target.

**Data and access** — data sources and sensitivity, authentication and user
roles, integrations, expected volume, reliability needs.

**Constraints** — budget and paid-service limits, analytics needs, hosting and
deployment targets, production restrictions, security or compliance
requirements.

**GitHub** — host, identity, authorized repositories, allowed actions, branch
and review rules, CI requirements.

**Team** — the profile ids for the other five agents. Confirmed with the owner,
not assumed:

| Teammate | Expected profile id |
|---|---|
| Jarvis (chief of staff) | `jarvis` |
| Marketing | `marketing` |
| Sales | `sales` |
| Support (customer support) | `customer-support` |
| Ads | `ads` |

Jarvis' id matters most, because it is where scope, budget, risk acceptance,
launch timing, and deployment approval go.

## What is never stored

Credentials, tokens, private keys, cookies, customer records, production data,
payment data, health data, and personal information the work does not need.

Use `templates/developer-profile.md` and write the result to
`local/developer-profile.md`.

## Context classification

Onboarding keeps six categories separate, and so does every later report:

| Category | Meaning |
|---|---|
| Owner-confirmed facts | the owner said this |
| Observed repository facts | inspection found this |
| Sourced technical facts | official documentation says this, with the source |
| Calculations | computed, with the inputs shown |
| Inferences | reasoned, and unverified |
| Unknowns | still missing, and it matters |
| Permission boundaries | what the profile may and may not do here |

Collapsing these is how a guess reaches an owner looking like a fact.

## Defaults applied when the owner has not said otherwise

| Setting | Default |
|---|---|
| Delivery mode | `local_build` |
| Data mode | synthetic |
| GitHub access | selected repositories, read-only |
| Deployment | none |
| Production access | none |
| Accessibility | keyboard operable, labelled controls, WCAG AA contrast |

Every default is stated in the handoff when it is applied, so the owner can
override it rather than discover it.
