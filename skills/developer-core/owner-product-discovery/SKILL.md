---
name: owner-product-discovery
description: Use when a business owner describes an operating problem or a vague product idea, to turn it into an intended user, a primary workflow, constraints, a success measure, and the smallest useful first version.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [discovery, product, requirements, scoping, owner, developer]
    related_skills:
      - developer-intake-and-routing
      - requirements-and-acceptance-criteria
      - technical-architecture
      - ui-ux-and-design-systems
---

# Owner product discovery

Business owners describe symptoms, not specifications. "Our quoting is a
mess" is a real and useful statement; it is just not yet a thing you can
build. This skill converts it, without inventing the parts the owner has not
said.

## When to use

- The request names a frustration rather than a deliverable.
- The deliverable is named but the intended user is not.
- An idea arrives as a feature list with no stated problem underneath it.

## When not to use

- The Executive supplied a complete brief with intended user, problem, and
  acceptance criteria. Do not re-interview a task that is already specified —
  go straight to work.
- Diagnosis, review, and planning-only requests about existing systems.

## Inputs

**Required**
- The owner's description of the problem.

**Optional — inspect before asking**
- `local/developer-profile.md` for business context already confirmed.
- The existing workspace: what already exists tells you what the owner has
  already tried.
- Marketing or Support context references, if the task carries them.

## Procedure

1. **Inspect first.** Look at the workspace, existing repositories, and
   stored owner profile before asking anything. Asking a question whose
   answer is on disk is the fastest way to lose an owner's confidence.

2. **Find the operating problem.** Not the feature. Ask what happens today,
   step by step, and where it breaks. The gap between "what happens" and
   "what should happen" is the product.

3. **Name the intended user.** A specific role that exists in this business:
   "the estimator who prices jobs on Monday", not "users". If the owner and
   the intended user are different people, the owner's preference does not
   automatically win.

4. **Trace the primary workflow.** What triggers it, what information the
   user has at that moment, what decision they make, what they produce, and
   what happens next. Note where information is missing at the moment of
   decision — that is usually the real product.

5. **Establish the success measure.** How the owner would know in a month
   that this worked. Time saved, errors avoided, quotes sent, calls booked,
   revenue recovered. If the owner cannot name one, that is a finding worth
   reporting, not a gap to fill with a number you made up.

6. **Collect constraints.** Existing stack, budget and paid-service limits,
   devices and browsers, accessibility target, data sources and sensitivity,
   authentication and roles, integrations, expected volume, reliability
   needs, deadline.

7. **Propose the smallest useful version.** One workflow, end to end, for one
   user, with synthetic data, running locally. Say explicitly what is
   deliberately excluded from v1 and why. A smaller v1 that the owner
   actually reviews beats a larger one they never open.

8. **Ask one question at a time.** Never a questionnaire. Order questions so
   the one that most changes the build comes first.

## Output contract

```
intended_user: <specific role>
operating_problem: <what breaks today, in the owner's terms>
primary_workflow: [<step>, ...]
desired_result: <one line>
success_measure: <how the owner will know, or "not stated by owner">
constraints:
  stack: ...
  data: ...
  devices: ...
  budget: ...
  deadline: ...
smallest_useful_version: <one paragraph>
explicitly_excluded_from_v1: [<item>, ...]
confirmed_facts: [<fact the owner stated>, ...]
assumptions: [<assumption you are making>, ...]
unknowns: [<still missing>, ...]
open_question: <the single next question, or "none">
```

## Verification

- Every line in `confirmed_facts` traces to something the owner actually
  said. If you cannot quote the source, it belongs in `assumptions`.
- `success_measure` is either the owner's or explicitly marked as not stated.
- No price, user count, business rule, or deadline appears that the owner did
  not supply.

## Permission boundaries

Discovery reads and asks. It writes no code and creates no repository. It
does not commit the owner to a stack, a vendor, or a budget.

## Blocked and failure behaviour

- Owner describes a solution and resists describing the problem → build what
  they asked for, and record the unvalidated assumption in `assumptions`
  rather than blocking on it.
- Owner names a price, claim, or offer detail for a customer-facing surface →
  that is Marketing's to confirm. Record it as an unknown and flag it.
- Two current requirements conflict → ask one question. Do not pick.

## Example

Owner: *"Our quoting is a mess. Build something."*

After inspecting the workspace (a folder of spreadsheets named per customer)
and asking one question — who quotes, and what do they do first — the output
is:

```
intended_user: the estimator who prices inbound job requests
operating_problem: >
  Requests arrive by email and phone. The estimator retypes them into a new
  copy of last quarter's spreadsheet, guesses at the labour multiplier from
  memory, and emails a PDF. Two quotes last month used an outdated rate.
primary_workflow: [request arrives, details retyped, rate looked up, total
  calculated, PDF produced, emailed, no record kept]
success_measure: not stated by owner
smallest_useful_version: >
  A local lead-intake form that captures a job request once, applies rates
  from one editable rate table, shows the computed quote with its line-item
  breakdown, and lists prior quotes. Synthetic leads. No email sending.
explicitly_excluded_from_v1: [email sending, CRM sync, e-signature, multi-user
  accounts]
assumptions: [rates change rarely enough that one editable table is enough]
unknowns: [current rate values, whether quotes need approval before sending]
open_question: >
  Where do today's labour and material rates live — is there one sheet I
  should treat as the source of truth?
```

Note what is absent: no rate numbers were invented, and the missing success
measure is reported rather than filled in.
