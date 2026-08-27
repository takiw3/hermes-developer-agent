# ADR-<n>: <the decision, as a question>

- Date:
- Status: proposed | accepted | superseded by ADR-<n>
- Deciders: developer profile, confirmed by <owner or Executive>

## Context

What made this a decision rather than an obvious choice. The constraint that
forces a tradeoff, in one paragraph.

## Options considered

### Option A: <name>

- Pros:
- Cons:

### Option B: <name>

- Pros:
- Cons:

## Decision

**Chosen: <option>**

Because: <the acceptance criterion or constraint that decided it — not a
preference>

**What we gave up:** <what the rejected option was genuinely better at. An
ADR with no cost recorded is marketing, not a decision.>

**What would make us revisit this:** <the concrete trigger>

## Consequences

### Interfaces

<signatures, endpoints, or module boundaries other code now depends on>

### Data model

| Entity | Fields | Owner | Classification | Retention |
|---|---|---|---|---|
|  |  |  | synthetic / internal / personal / financial |  |

### Permissions

| Actor | May read | May write | Denied behaviour |
|---|---|---|---|

### Failure paths

| Condition | System behaviour | What the user sees |
|---|---|---|
| dependency unavailable |  |  |
| malformed input |  |  |
| timeout |  |  |
| concurrent write |  |  |

### Cost assumptions

What runs free locally, what costs money at what volume, and what needs a
paid account the owner has not yet agreed to.

### Migration

<plan, or "none needed">

### Rollback

<plan, or "none needed">

### Test strategy

| Layer | Approach |
|---|---|

## Open question

<exactly one, or "none">
