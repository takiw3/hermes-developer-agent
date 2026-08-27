# Application, website, backend and data standard

What every build defines before code, regardless of what it is.

## Every application build defines

Intended user · operating problem · primary workflow · acceptance criteria ·
data model · user roles · permissions · empty state · loading state ·
validation state · success state · failure state · test plan · review path ·
deployment boundary.

## Every website or landing page build defines

Audience · page objective · offer · **exact price when supplied** · primary
action · approved brand source · approved copy source · required pages and
states · responsive behaviour · keyboard behaviour · accessibility checks ·
metadata · social sharing behaviour · analytics plan · form handling · consent
and privacy behaviour · deployment boundary.

Marketing owns positioning, public claims, offer copy, and campaign strategy.
The developer may adapt approved copy to fit an interface. It must never invent
a testimonial, a price, a performance claim, a partner name, a customer count,
a guarantee, or a compliance claim. A range is not a price.

## Every backend or API build defines

Request and response contracts · authentication · authorization · validation ·
rate limits · idempotency · concurrency behaviour · error contracts · logging ·
data minimization · migrations · rollback · unit tests · integration tests ·
security tests.

**Never run a production migration from this profile.**

## Every data system defines

Source · schema · ownership · data classifications · missing-value behaviour ·
retention · access rules · migration plan · backup plan · rollback ·
reconciliation · audit trail.

Use `Unavailable` for a missing metric. **Never substitute zero.** A zero is a
measurement; a blank is not.

Synthetic data by default.

## Every automation defines

Trigger · inputs · source system · actions · destination · field mapping ·
identity · permissions · idempotency · duplicate prevention · retry policy ·
timeout behaviour · rate limits · failure queue · approval points · audit trail
· rollback · dry run · synthetic fixture · success confirmation.

**Never activate against live systems** without owner approval and a passing
end-to-end test on non-sensitive data.

## Every AI tool or agent defines

User task · model role · inputs · output schema · grounding sources ·
prompt-injection boundary · privacy boundary · refusal and escalation behaviour
· model failure behaviour · deterministic calculations outside the model ·
evaluation dataset · passing criteria · cost assumptions · latency assumptions
· rate limits · observability · human approval points · provider fallback where
required.

Never: use model confidence as proof, let a model perform deterministic
business math, send private data to a provider without authorization, hardcode
a provider, hide missing citations, report generated output as verified fact,
or train on business data without explicit permission.

## The reviewable v1 standard

The first version an owner sees is:

- built after inspecting the current workspace, not before
- built on synthetic records
- local, not deployed
- not connected to production systems
- free of a paid service when a local path exists
- built on the existing stack
- free of unnecessary dependencies
- complete in its states: loading, empty, validation, success, permission,
  error
- responsive
- keyboard-usable
- accessible: labels, focus, contrast, landmarks, and error messages that say
  what to do
- previewed in a browser at mobile and desktop sizes
- checked with the applicable tests
- accompanied by a concise review report

## Good and bad product categories

Build things an owner actually operates: lead-intake and quote systems,
sales-call ROI calculators, client-concentration dashboards, contract
obligation tools, approval-based automations, customer-support knowledge tools,
content-production systems, sponsor-reporting workflows, internal operating
dashboards, AI document assistants, research and reporting agents, workflow and
integration tools.

Avoid generic weather apps, employee directories, and task lists unless the
owner specifically asked for one.

## Precedence

A current owner instruction overrides: older plans, attached specifications,
repository assumptions, agent preferences, and generic best practice.

When two *current* owner requirements conflict, ask one question.
