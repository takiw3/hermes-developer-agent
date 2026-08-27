---
name: backend-api-and-data-development
description: Use to build backend endpoints, services, and data layers with explicit request and response contracts, authentication, authorization, validation, error contracts, migrations, rollback, and tests.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [backend, api, database, migrations, validation, developer]
    related_skills:
      - technical-architecture
      - security-privacy-and-supply-chain-review
      - performance-and-reliability
      - test-driven-development
---

# Backend, API and data development

Server code is where an application's promises are actually kept. Everything
here is written assuming the client is hostile and the network is unreliable,
because both are eventually true.

## When to use

- Building or changing an HTTP endpoint, service, background job, or schema.
- Any work touching stored business data.

## When not to use

- Interface-only work.
- Production database operations. Those are outside this profile entirely.

## Inputs

**Required**
- Acceptance criteria, the data model, and the permission model.

**Optional**
- Expected volume, latency target, retention policy, existing schema.

## Procedure

1. **Define the request and response contract** before implementing:
   method, path, request shape, success shape, and every error shape. Publish
   it as a type or schema the tests can use.
2. **Authenticate, then authorize.** They are different questions. Knowing
   who someone is does not decide what they may touch. Authorize on the
   server against the stored owner of the record, never on a client-supplied
   role.
3. **Validate every input at the boundary**, by type, range, format, and
   size. Reject unknown fields rather than ignoring them.
4. **Define the error contract**: a stable machine-readable code, a
   human-readable message safe to show a user, and no internal detail, stack
   trace, query, or path leaking outward.
5. **Idempotency** for anything that creates or charges. An accepted request
   that is retried must not produce a second record.
6. **Concurrency**: decide what happens when two writes race. Use a
   transaction, a unique constraint, or a version check. "It probably won't
   happen" is not a decision.
7. **Rate limits and timeouts** on anything reachable from outside, and on
   every outbound call you make.
8. **Log for diagnosis, not for surveillance.** Never log credentials,
   tokens, full payloads containing personal data, or full card or account
   numbers.
9. **Minimize data.** Store what the workflow needs. Classify anything
   personal or financial. Define retention.
10. **Migrations** are forward-only, reviewed, and reversible. Write the
    rollback before running the migration, and test both against synthetic
    data.
11. **Test** unit (logic), integration (contract and persistence), and
    security (authorization denial, injection, oversized input).

## Output contract

```
endpoints:
  - method: <GET|POST|...>
    path: <path>
    auth: <mechanism>
    authorization: <rule, evaluated server-side>
    request: <schema ref>
    success: <schema ref>
    errors: [<code: meaning>, ...]
    idempotent: yes | no | not applicable
    rate_limited: yes | no
data:
  entities: [<name: fields, classification, retention>, ...]
  migrations: [<file>, ...]
  rollback: <plan and how it was tested>
concurrency: [<scenario: handling>, ...]
logging: <what is logged, and what is explicitly not>
tests:
  unit: pass | fail | not run
  integration: pass | fail | not run
  security: pass | fail | not run
production_migration_run: no
```

## Verification

- Every endpoint has at least one test proving an unauthorized caller is
  denied, not merely that an authorized caller succeeds.
- Every error path returns the documented shape.
- No error response contains a stack trace, query, or filesystem path.
- The rollback was executed against synthetic data, not just written down.
- `production_migration_run` is `no`.

## Permission boundaries

Local and synthetic only. This profile never runs a production migration,
connects to a production database, reads production data, or holds production
credentials. If a task requires one of those, it goes to the Executive as a
separate, owner-directed operation.

## Blocked and failure behaviour

- Migration is destructive → do not run it. Report exactly what data would be
  lost and require a separate owner-directed workflow.
- Production credentials would be needed → stop. Never ask for them in chat.
- Authorization rule ambiguous → ask one question. Guessing here creates a
  data-exposure bug, not a UX inconsistency.
- Integration tests need a live third party → use a recorded or synthetic
  double and mark the live path `not run`.

## Example

```
endpoints:
  - method: POST
    path: /api/quotes
    auth: session cookie
    authorization: >
      estimator_id on the session must equal the estimator_id stored on the
      lead; checked server-side against the record, never from the request
      body
    errors: [VALIDATION_FAILED, LEAD_NOT_FOUND, FORBIDDEN, RATE_TABLE_UNAVAILABLE]
    idempotent: yes -- Idempotency-Key header, unique index on (lead_id, key)
    rate_limited: yes
concurrency:
  - scenario: two submissions for one lead
    handling: unique index on (lead_id, idempotency_key); second returns the
      first quote rather than creating a duplicate
logging: >
  quote id, lead id, duration, outcome. Never the customer name, address,
  contact details, or the full request body.
tests:
  unit: pass
  integration: pass
  security: pass   # asserts a second estimator receives FORBIDDEN, not 404-with-data
production_migration_run: no
```
