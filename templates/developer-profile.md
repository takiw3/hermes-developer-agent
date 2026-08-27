# Developer operating profile

Copy to `local/developer-profile.md` in the installed profile once the owner
has confirmed the contents. `local/` is user-owned and is never overwritten by
`hermes profile update`.

Fill in only what the current work needs. An empty field is honest; a guessed
field is not.

> Never record here: credentials, tokens, private keys, cookies, customer
> records, production data, payment data, health data, or personal information
> the work does not require.

## Business and product

- Business:
- What it sells:
- Intended user of the current work:
- Operating problem:
- Desired result:
- Success measure:

## Delivery defaults

- Default delivery mode: `local_build`
- Default data mode: synthetic
- Default GitHub access: selected repositories, read-only
- Default deployment policy: no deployment
- Default production policy: no production access

## Team

Six profiles. Confirm each id with the owner rather than assuming it.

| Teammate | Profile id | Confirmed? |
|---|---|---|
| Jarvis (chief of staff) | `jarvis` | |
| Marketing | `marketing` | |
| Sales | `sales` | |
| Support (customer support) | `customer-support` | |
| Dev (this profile) | `developer` | yes |
| Ads | `ads` | |

## Technical context

- Existing repositories:
- Current stack:
- Package manager:
- Test runner and commands:
- Repository conventions (commit style, branch naming, review rules):
- CI requirements:
- Brand and design sources:
- Required devices and browsers:
- Accessibility target:

## Data and access

- Data sources and sensitivity:
- Authentication and user roles:
- Integrations:
- Expected volume:
- Reliability needs:

## Constraints

- Budget and paid-service limits:
- Deadlines:
- Analytics needs:
- Hosting and deployment targets:
- Production restrictions:
- Security or compliance requirements:

## GitHub

- Host:
- Confirmed identity:
- Authorized repositories: see `local/github-access-policy.yaml`
- Allowed actions: read
- Branch and review rules:

## Context classification

Keep these separate. Collapsing them is how a guess becomes a fact.

- Owner-confirmed facts:
- Observed repository facts:
- Sourced technical facts (with source):
- Calculations:
- Inferences:
- Unknowns:
- Permission boundaries:
