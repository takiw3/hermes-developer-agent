---
name: website-and-landing-page-development
description: Use to build a responsive website or landing page from approved Marketing copy and brand context, with defined page objective, states, metadata, form handling, consent behaviour, and accessibility checks.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [website, landing-page, marketing, responsive, seo, developer]
    related_skills:
      - ui-ux-and-design-systems
      - browser-responsive-and-accessibility-qa
      - cross-team-developer-handoffs
---

# Website and landing page development

Marketing owns what the page says. You own whether it works, on every device,
for every visitor, including the ones using a keyboard.

## When to use

- A landing page, marketing site, or public-facing page build.
- Converting an approved Marketing brief into a working page.

## When not to use

- Application interfaces behind a login — use `web-application-development`.
- When approved copy does not exist yet. Ask for it first.

## Inputs

**Required**
- Audience and page objective.
- The offer, and the exact price when the page sells something.
- The primary action.
- Approved copy source and approved brand source.

**Optional**
- Required pages, analytics plan, form destination, consent requirements.

## Procedure

1. **Confirm the copy is approved.** Marketing owns positioning, public
   claims, offer copy, and campaign strategy. You may adapt approved copy to
   fit the interface — shorten a heading, split a paragraph. You may not
   write a new claim.
2. **Never invent** a testimonial, a price, a performance claim, a partner
   name, a customer count, a guarantee, or a compliance claim. If the brief
   is missing an exact price for something the page sells, that is your one
   question. A range is not a price.
3. **Define the page objective and single primary action.** One page, one
   thing to do next.
4. **Build the page structure** with real landmarks and one `h1`, heading
   levels in order.
5. **Build every state the page can be in**: default, form validation error,
   submission in flight, submission success, submission failure. A form that
   only has a success path will lose leads silently.
6. **Handle the form honestly.** Validate on the client for speed and on the
   server for truth. Never post to an endpoint the owner has not confirmed.
   Never place personal data in a URL or query string.
7. **Responsive behaviour** at the target widths, verified in a browser.
8. **Keyboard and accessibility**: tab order, visible focus, labelled fields,
   errors tied to fields, contrast, reduced motion.
9. **Metadata and sharing**: title, description, canonical, Open Graph and
   Twitter tags, favicon, and a sensible share image.
10. **Consent and privacy**: if analytics or non-essential cookies are used,
    the page must ask, and declining must actually work. Default to the
    privacy-preserving option.
11. **Analytics**: implement what Marketing specified. Do not add tracking
    nobody asked for.

## Output contract

```
pages: [<path: objective>, ...]
primary_action: <one>
copy_source: <approved reference>
brand_source: <approved reference>
price_shown: <exact figure, or "none -- page does not sell">
states_built: [default, validation, submitting, success, failure]
form:
  destination: <confirmed endpoint, or "not configured">
  client_validation: yes | no
  server_validation: yes | no
  personal_data_in_url: no
metadata: [title, description, canonical, og, twitter, favicon]
consent: <behaviour, or "no non-essential cookies used">
analytics: <what was implemented, or "none requested">
responsive_checked: [<width>, ...]
accessibility_checks: [<check: pass|fail|not run>, ...]
invented_claims: none
```

## Verification

- `invented_claims: none` is literally true. Every claim traces to the
  approved source.
- The exact price on the page matches the brief character for character.
- The form's failure state was triggered and observed, not assumed.
- Contrast, focus, labels, and heading order were checked in a browser, or
  reported `not run`.
- No personal data appears in any URL.

## Permission boundaries

Builds locally. Does not publish, deploy, connect a domain, create an
analytics account, or send a form submission anywhere real. Does not write
marketing claims.

## Blocked and failure behaviour

- Approved copy missing → ask one question and build the structure with
  clearly marked placeholders that could never ship by accident.
- Exact price missing → ask one question. Never a range, never a guess.
- Form destination not confirmed → build the form, validate it, and report
  `destination: not configured` rather than posting somewhere plausible.
- Marketing brief contains a claim that looks like a compliance or
  performance guarantee → flag it back to Marketing rather than rendering it.

## Example

```
copy_source: kanban task 218, brand_context_reference: marketing/brief-218
price_shown: none -- brief did not state one
states_built: [default, validation, submitting, success, failure]
form:
  destination: not configured
  personal_data_in_url: no
invented_claims: none
open_question: >
  The brief says "starts at a low monthly price" for the headline offer. What
  exact figure should the page show? I will not publish a range.
```

The page is built and reviewable. The one blocking fact is asked for once,
and nothing was invented to paper over it.
