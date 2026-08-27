---
name: integration-development
description: Use when connecting to a third-party API, to verify the current official documentation, required permissions, rate limits, test accounts, error contracts, and data boundaries before writing integration code.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [integration, api, third-party, rate-limits, oauth, developer]
    related_skills:
      - automation-workflow-development
      - backend-api-and-data-development
      - security-privacy-and-supply-chain-review
---

# Integration development

Third-party APIs change, and model training data goes stale. Verify the
current contract against official documentation before writing code against
remembered endpoints.

## When to use

- Integrating any external service.
- Debugging an integration that used to work.

## When not to use

- Internal services inside the same repository.

## Inputs

**Required**
- The service, and what the integration must accomplish.
- Which account or workspace it targets.

**Optional**
- Existing credentials location, sandbox availability, expected volume.

## Procedure

1. **Read the current official documentation.** Confirm the base URL,
   authentication scheme, endpoint paths, request and response shapes, and
   versioning header. Note the documentation date. Do not write against an
   endpoint you remember.
2. **Determine the minimum permissions or scopes** the task actually needs.
   Request those. A scope that is convenient later is a scope that leaks now.
3. **Find the sandbox or test account.** Build against it. If the service has
   none, that is a material risk to report before writing code.
4. **Record rate limits** — requests per window, burst behaviour, and the
   response shape on limit — and implement backoff from the start.
5. **Map the error contract**: authentication failure, permission failure,
   not found, validation failure, conflict, rate limit, and server error.
   Decide the product behaviour for each.
6. **Define the data boundary.** What leaves the owner's systems, what comes
   back, what is stored, and what is classified as personal or financial.
   Send the minimum.
7. **Handle credentials properly.** They come from the owner's secure store
   or environment at runtime. Never in source, never in a repository, never
   in a URL, never in a command argument, never in a log, never pasted into
   chat.
8. **Implement with timeouts, retries on retryable errors only, and
   idempotency** on anything that creates.
9. **Test against the sandbox** and against recorded fixtures for the error
   paths a sandbox will not produce on demand.
10. **Record what you verified and when**, including the documentation URL
    and date, so the next person knows what has aged.

## Output contract

```
service: <name>
documentation:
  url: <official docs url>
  verified_on: <date>
auth_scheme: <mechanism>
scopes_requested: [<minimum scope>, ...]
scopes_declined: [<scope offered but not needed>, ...]
sandbox: available | unavailable
endpoints: [<method path: purpose>, ...]
rate_limits: <limit and backoff implemented>
error_contract: [<status/code: product behaviour>, ...]
data_boundary:
  sent: [<field>, ...]
  received: [<field>, ...]
  stored: [<field: classification>, ...]
credential_storage: <where, and confirmed not in source>
idempotency: <mechanism, or "not applicable">
tests: [<scenario: pass|fail|not run>, ...]
```

## Verification

- Every endpoint used was confirmed against official documentation in this
  session, with the URL recorded.
- Scopes requested are the minimum; anything declined is listed, which proves
  the question was asked.
- No credential appears in source, output, logs, or command arguments.
- Error paths were tested with fixtures, not assumed.
- Rate-limit backoff exists before the first live call, not after the first
  outage.

## Permission boundaries

Builds against sandbox or synthetic data. Never creates an account, accepts
terms, authorizes an OAuth application, or makes a purchase. Never handles a
credential value directly — the owner installs credentials themselves.

## Blocked and failure behaviour

- Official documentation contradicts what the task assumed → report the
  difference and ask one question before building.
- No sandbox exists → report it as a risk and build against recorded
  fixtures; do not test against the owner's live account without approval.
- Credential missing → return `needs_setup` with what the owner must create
  and where to put it. Never ask them to paste it in chat.
- Service requires broader scopes than the task needs → report exactly what
  is over-broad and let the owner decide.

## Example

```
service: <owner-selected CRM>
documentation:
  url: <official docs url read this session>
  verified_on: 2026-08-27
scopes_requested: [contacts.read, deals.write]
scopes_declined: [contacts.write, users.read, admin]
sandbox: available
rate_limits: 100 req/10s; token-bucket client with jittered backoff on 429
error_contract:
  - "401: mark integration disconnected, prompt owner to reauthorize, do not retry"
  - "403: surface the missing scope by name, do not silently degrade"
  - "429: back off and retry, max 3"
  - "409: treat as already-created, fetch and return the existing record"
data_boundary:
  sent: [lead name, email, job type]
  received: [deal id, stage]
  stored: [deal id, lead id]     # no customer contact details stored locally
credential_storage: owner's environment at runtime; confirmed absent from source
tests:
  - "401 fixture -> disconnected state shown: pass"
  - "429 fixture -> backoff then success: pass"
  - "live sandbox create -> pass"
```

Three write scopes were offered and declined. That line is the evidence the
question was asked.
