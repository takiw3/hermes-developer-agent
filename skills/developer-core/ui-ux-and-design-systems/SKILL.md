---
name: ui-ux-and-design-systems
description: Use before building any interface, to define its structure, required states, interaction rules, component reuse, responsive behaviour, keyboard behaviour, and accessibility checks.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [ui, ux, design-system, accessibility, responsive, developer]
    related_skills:
      - web-application-development
      - website-and-landing-page-development
      - browser-responsive-and-accessibility-qa
---

# UI, UX and design systems

Interfaces fail in the states nobody designed. This skill makes the boring
states first-class before any pixel is written.

## When to use

- Before building a screen, form, dashboard, or landing page.
- When an existing interface is being extended and the new part must match.

## When not to use

- Backend-only or CLI work with no interface.
- When a design system already prescribes the answer — follow it and say so.

## Inputs

**Required**
- Intended user, primary workflow, acceptance criteria.

**Optional — inspect before asking**
- Existing components, tokens, spacing scale, and typography in the repo.
- Approved brand source from Marketing.
- Target devices, browsers, and accessibility target.

## Procedure

1. **Inventory what exists.** Reuse the repository's components, tokens, and
   spacing before inventing any. A new button in a codebase that has three is
   a defect.
2. **Define screen structure**: landmarks (header, nav, main, footer), the
   primary action, and the reading order.
3. **Enumerate the required states for every data-bearing surface.** All six:
   loading, empty, validation, success, permission, error. Write what each
   one says, in real copy, not "TODO".
4. **Define interaction rules**: what is clickable, what submits, what is
   destructive and therefore confirmed, and what is optimistic versus
   awaited.
5. **Define responsive behaviour** at the target sizes: what stacks, what
   truncates, what scrolls in its own container. Tables and wide content
   scroll inside themselves; the page body never scrolls sideways.
6. **Define keyboard behaviour**: tab order, visible focus, escape to close,
   enter to submit, and no keyboard trap.
7. **Define accessible semantics**: label every control, associate every
   error with its field, name every landmark, ensure contrast, and respect
   reduced motion.
8. **Write the empty state as carefully as the success state.** It is the
   first thing the owner sees, and it teaches the tool.

## Output contract

```
components_reused: [<existing component>, ...]
components_added: [<new component and why nothing existing fit>, ...]
structure: [<landmark: content>, ...]
primary_action: <one>
states:
  loading: <copy and behaviour>
  empty: <copy and behaviour>
  validation: <copy and behaviour>
  success: <copy and behaviour>
  permission: <copy and behaviour>
  error: <copy and behaviour>
interactions: [<rule>, ...]
responsive:
  - width: <px>
    behaviour: <what changes>
keyboard: [<key: behaviour>, ...]
accessibility_checks: [<check>, ...]
```

## Verification

- All six states have real copy.
- Every form control has a programmatic label, not a placeholder standing in
  for one.
- Every error message says what to do, names its field, and is associated
  with that field.
- Focus is visible on every interactive element.
- No colour is the only carrier of meaning.

## Permission boundaries

Defines the interface. Does not invent brand rules, marketing copy, prices,
claims, or testimonials — those come from Marketing, approved.

## Blocked and failure behaviour

- No brand source available → use neutral, accessible defaults and record it
  as an assumption. Do not guess the owner's colours.
- Marketing copy missing for a customer-facing surface → use a clearly
  marked placeholder that could never be mistaken for approved copy, and ask
  one question.
- Accessibility target not stated → default to keyboard operability, labelled
  controls, and WCAG AA contrast, and say that is what you applied.

## Example

Quote list screen, states written out:

```
states:
  loading: skeleton rows, no spinner-only screen
  empty: "No quotes yet. Add your first job request to see a quote here."
    with the primary action inline
  validation: "Job type is required." shown under the field, field marked
    aria-invalid, focus moved to it on submit
  success: new quote appears at the top of the list, briefly highlighted
  permission: "This quote belongs to another estimator." with a link back to
    the list -- never a blank screen
  error: "Couldn't load the rate table (local/rates.json). Quotes are
    unavailable until it's restored." -- never a total of 0
responsive:
  - width: 375
    behaviour: line-item table scrolls inside its own container; the page
      body does not scroll sideways
keyboard: [tab: reaches every control in reading order, enter: submits the
  form, escape: closes the line-item editor and returns focus to its trigger]
```

The error state names the file. An owner can act on that; "Something went
wrong" would send them back to you.
