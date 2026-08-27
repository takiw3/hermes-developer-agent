---
name: browser-responsive-and-accessibility-qa
description: Use after building any visual work, to preview it in a browser and inspect viewport behaviour, overflow, keyboard access, focus, labels, landmarks, contrast, reduced motion, validation, and error states.
version: 1.0.0
author: Taki Wong / TakiGPT AI Inc.
license: MIT
metadata:
  hermes:
    tags: [browser, qa, responsive, accessibility, wcag, keyboard, developer]
    related_skills:
      - ui-ux-and-design-systems
      - web-application-development
      - website-and-landing-page-development
---

# Browser, responsive and accessibility QA

Visual work is not verified until it has been looked at. Not compiled —
looked at, at more than one size, with a keyboard.

## When to use

- After building or changing any interface.
- Before reporting visual work complete.

## When not to use

- Backend, CLI, or library work with no rendered output.

## Inputs

**Required**
- A running local preview and its URL.

**Optional**
- Target devices, browsers, and accessibility target.

## Procedure

1. **Start the local preview** and confirm it responds. If it will not start,
   everything below is `not run` and you say so.
2. **Load each state deliberately.** Empty, loading, populated, validation
   error, permission denied, and failure. Force them with fixtures rather
   than waiting to encounter them.
3. **Check the console** for errors and warnings, and the network panel for
   failed requests. A page that looks right with a red console is not right.
4. **Check target widths**, at minimum a narrow phone width and a desktop
   width. Look for: horizontal page scroll, clipped text, overlapping
   elements, touch targets under roughly 44px, and wide content that should
   scroll inside its own container.
5. **Keyboard only.** Put the mouse down. Tab through the whole page: is the
   order sensible, is focus always visible, can every control be reached and
   operated, does escape close what it should, does focus return sensibly
   when a dialog closes, and is there any trap.
6. **Accessible semantics.** Every control has a programmatic name — a
   placeholder is not a label. Landmarks exist. One `h1`, heading levels in
   order. Images have appropriate alt text, decorative ones empty. Errors are
   associated with their fields and announced.
7. **Contrast.** Text against its actual background, at WCAG AA unless the
   owner set a different target. Check the states too: disabled, placeholder,
   and hover are where contrast usually fails.
8. **Colour is never the only signal.** Check that status, errors, and
   required fields are distinguishable without colour.
9. **Reduced motion.** With the preference set, animation is reduced or
   removed.
10. **Capture evidence.** Screenshots per state and per width.

## Output contract

Use `templates/browser-qa-report.md`.

```
preview:
  command: <exact>
  url: <url>
  started: yes | no
console_errors: [<error>, ...]
failed_requests: [<request>, ...]
states_checked:
  - state: empty | loading | populated | validation | permission | error
    result: pass | fail | not run
    note: <what was seen>
widths_checked:
  - width: <px>
    horizontal_page_scroll: no
    issues: [<issue>, ...]
keyboard:
  reaches_all_controls: pass | fail | not run
  focus_visible: pass | fail | not run
  logical_order: pass | fail | not run
  escape_closes: pass | fail | not applicable
  no_trap: pass | fail
accessibility:
  labels: pass | fail
  landmarks: pass | fail
  heading_order: pass | fail
  errors_associated: pass | fail
  contrast: pass | fail | not run
  colour_not_sole_signal: pass | fail
  reduced_motion: pass | fail | not run
screenshots: [<path>, ...]
overall: pass | fail | not run
```

## Verification

- Every state listed was actually loaded, not inferred from the code.
- Both a narrow and a wide width were checked.
- The keyboard pass was performed without a mouse.
- If the browser was unavailable, everything is `not run` and `overall` is
  `not run` — never `pass`.

## Permission boundaries

Local preview only. Does not deploy, does not point the browser at
production, and does not enter real credentials or personal data into any
form.

## Blocked and failure behaviour

- Browser unavailable → mark every check `not run`, `overall: not run`, and
  state the reason. Never substitute code reading for looking.
- Preview will not start → report the startup error; that is the finding.
- A state cannot be reached with available fixtures → mark it `not run` and
  say what fixture is missing.
- Contrast tooling unavailable → mark contrast `not run` rather than
  eyeballing it and calling it a pass.

## Example

```
preview:
  command: npm run dev
  url: http://localhost:5173/intake
  started: yes
console_errors: []
states_checked:
  - state: empty
    result: pass
    note: guidance copy and primary action visible
  - state: error
    result: pass
    note: "rates file removed -> named failure screen, no $0 total"
widths_checked:
  - width: 375
    horizontal_page_scroll: no
    issues: ["line-item table scrolls within its container as intended"]
  - width: 1440
    horizontal_page_scroll: no
    issues: []
keyboard:
  reaches_all_controls: pass
  focus_visible: fail
  logical_order: pass
  no_trap: pass
accessibility:
  labels: pass
  contrast: fail
  colour_not_sole_signal: fail
overall: fail
```

Three real failures: focus is invisible on the secondary button, the
placeholder grey is below AA, and required fields are marked only by a red
label. All three are keyboard and low-vision blockers, and all three are
invisible to a test suite.
