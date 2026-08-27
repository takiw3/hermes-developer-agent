---
name: technical-architecture
description: Use when a build needs a design decision before code, to produce a proportionate architecture covering interfaces, data, permissions, failure paths, cost, migration, tests, and the tradeoff that was actually made.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [architecture, design, adr, tradeoffs, developer]
    related_skills:
      - repository-change-planning
      - backend-api-and-data-development
      - performance-and-reliability
      - security-privacy-and-supply-chain-review
---

# Technical architecture

Proportionate design. A quote calculator does not need an event bus. A
multi-tenant billing system does not survive on "we'll figure it out". Match
the design effort to the cost of being wrong.

## When to use

- A decision is hard to reverse: data model, authentication, tenancy,
  persistence, or a public interface.
- Two reasonable approaches exist and the choice has consequences.
- The owner asked what it would take.

## When not to use

- Changes inside an existing, settled design. Follow the existing pattern.
- When the honest answer is "use the existing stack the obvious way" — say
  that instead of manufacturing a decision.

## Inputs

**Required**
- Acceptance criteria.
- Existing stack, package manager, and conventions from inspection.

**Optional**
- Expected volume, reliability needs, budget and paid-service limits,
  deadline, data sensitivity.

## Procedure

1. **State the decision** in one sentence, as a question with real options.
2. **Reuse before you add.** The existing stack is the default. A new
   framework, database, queue, or paid service must be justified against a
   criterion, not a preference.
3. **Define interfaces** — the function signatures, endpoints, or module
   boundaries that other code depends on. These outlive the implementation.
4. **Define the data model**: entities, fields, types, relationships,
   ownership, and classification of anything personal or financial.
5. **Define permissions**: who may read, who may write, and what happens to
   someone who may not.
6. **Design the failure paths first.** What happens when the dependency is
   down, the input is malformed, the request times out, two writes race, the
   disk is full, the token expires. A design that only describes success is
   half a design.
7. **State cost assumptions** in the owner's terms: what runs free locally,
   what would cost money at what volume, and what requires a paid account.
   Never commit the owner to a paid service without asking.
8. **Plan migration and rollback** if existing data or a live interface is
   involved.
9. **Define the test strategy** per layer.
10. **Record the tradeoff you made and what you gave up.** An architecture
    note without a rejected option is marketing.

## Output contract

Use `templates/architecture-decision.md`.

```
decision: <the question>
options_considered:
  - option: <name>
    pros: [...]
    cons: [...]
chosen: <option>
because: <the criterion that decided it>
gave_up: <what the rejected option was better at>
interfaces: [<signature or endpoint>, ...]
data_model: [<entity: fields, ownership, classification>, ...]
permissions: [<actor: read/write scope>, ...]
failure_paths:
  - condition: <what goes wrong>
    behaviour: <what the system does>
    visible_to_user_as: <what they see>
cost_assumptions: [<assumption>, ...]
migration: <plan, or "none needed">
rollback: <plan, or "none needed">
test_strategy: [<layer: approach>, ...]
open_question: <single question, or "none">
```

## Verification

- The chosen option names the criterion that decided it, not a preference.
- Every external dependency is listed with what happens when it is
  unavailable.
- No paid service appears without an explicit cost note and an owner
  decision point.
- Every entity holding personal or financial data is classified.

## Permission boundaries

Architecture proposes. It does not provision infrastructure, create accounts,
sign up for services, or commit the owner to spending.

## Blocked and failure behaviour

- Volume or reliability needs unknown and they change the answer → ask one
  question; otherwise design for the stated case and record the assumption.
- The right answer requires a paid service → present it as a decision with
  cost, alongside the free local path, and let the owner choose.
- Requirements demand production access → stop. That is outside this
  profile's boundary; route to the Executive.

## Example

```
decision: Where does the quote rate table live?
options_considered:
  - option: hardcoded constant in the calculation module
    pros: [zero setup]
    cons: [owner cannot change a rate without a developer, rate history lost]
  - option: JSON file loaded and validated at startup
    pros: [owner-editable, diffable, no service needed, testable]
    cons: [no audit trail, no concurrent editing]
  - option: SQLite table with a rates admin screen
    pros: [audit trail, history]
    cons: [a schema and a screen to build and maintain for v1]
chosen: JSON file loaded and validated at startup
because: >
  AC-3 requires the owner to correct a rate without a developer; AC-4
  requires a loud failure when rates are missing. A validated file satisfies
  both with no service to run.
gave_up: >
  Rate change history. If the owner later needs to know which rate produced
  an old quote, this becomes the SQLite option.
failure_paths:
  - condition: rates file missing or malformed
    behaviour: loader throws at startup before any total is computed
    visible_to_user_as: a failure screen naming the file, not a $0 quote
cost_assumptions: [runs entirely locally, no paid service]
migration: none needed
rollback: revert the file
```

The tradeoff is stated and the trigger for revisiting it is written down.
