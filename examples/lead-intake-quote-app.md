# Example: lead-intake quote app

Owner, in direct chat: *"Our quoting is a mess. Build something."*

## Intake

```
request_type: implementation
delivery_mode: local_build        # defaulted; owner did not state one
repository: not resolved
intended_user: unknown
skills_selected: [owner-product-discovery]
next_action: routing to discovery; one question first
```

## Discovery, after inspecting the workspace

The workspace held a folder of per-customer spreadsheets. That was inspected
before any question was asked.

One question: *"Who quotes, and what do they do first?"*

```
intended_user: the estimator who prices inbound job requests
operating_problem: >
  Requests arrive by email and phone. The estimator retypes them into a copy
  of last quarter's spreadsheet, recalls the labour multiplier from memory,
  and emails a PDF. Two quotes last month used an outdated rate.
success_measure: not stated by owner
smallest_useful_version: >
  Local lead-intake form, one editable rate table, itemized quote, list of
  prior quotes. Synthetic leads. No email sending.
assumptions: [rates change rarely enough that one editable table suffices]
unknowns: [actual rate values, whether quotes need approval before sending]
```

Note `success_measure: not stated by owner`. It was not filled in with a
plausible number.

## Acceptance criteria

```
- AC-1  empty list -> guidance empty state, no error            [browser]
- AC-2  missing job type -> submission blocked, field marked    [e2e]
- AC-3  total = sum of line items computed in code              [unit]
- AC-4  rate file missing -> named failure state, never $0      [integration]
```

AC-4 is the one that matters commercially. A missing file must never become a
$0 quote a customer can accept.

## Build

```
worktree: ../wt-quote-intake
branch: wt/quote-intake
base_sha: a1b2c3d4e5f60718293a4b5c6d7e8f9012345678
files_added:
  - src/quote/rates.ts
  - src/quote/rates.test.ts
  - src/routes/intake.tsx
  - fixtures/leads.synthetic.json
dependencies_added: []
owner_uncommitted_paths_preserved: [src/rates.ts]
```

The owner's uncommitted `src/rates.ts` was never touched. Work happened in a
separate worktree.

## Verification

| Check | Command | Result |
|---|---|---|
| type check | `npm run typecheck` | pass |
| lint | `npm run lint` | pass |
| unit | `npm test` | pass |
| integration | `npm run test:integration` | **not run** — no integration suite in this repo |
| build | `npm run build` | pass |
| browser QA @375, @1440 | manual | pass |

| Criterion | Result | Evidence |
|---|---|---|
| AC-1 | pass | empty state checked at both widths |
| AC-2 | pass | e2e blocks submit, field marked `aria-invalid` |
| AC-3 | pass | unit tests cover standard, zero, and boundary rates |
| AC-4 | pass | renaming `rates.json` produces the named failure screen |

## Handoff

```
outcome: >
  Estimators enter a job request once and get an itemized quote from a single
  rate table. An unrecognised job type stops with a clear message instead of
  quietly producing a $0 quote.
where:
  run_command: npm install && npm run dev
  url: http://localhost:5173/intake
limitations:
  - quotes cannot be emailed yet
  - rates are edited by hand in one file
  - single user; no accounts
status: >
  changes written locally; tests passed locally for the working tree;
  repository write unavailable
next_decision:
  decision: whether emailing a quote is worth building next
  impact: saves a copy-paste and a manual send per quote
  effort: roughly a day, plus a mail provider decision
  confidence: medium
add_to_kanban: >
  Want me to add "email a quote from the app" to Kanban, or leave it until
  you have used this for a week?
```

The integration row stays `not run`. That is the point of the example.
