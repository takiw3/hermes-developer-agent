# Example: landing page from an approved Marketing brief

Marketing, via Kanban: audience, positioning, approved headline and body copy,
brand source, primary action. The brief says the offer *"starts at a low
monthly price."*

## What happened

The page was built. The price was not invented.

```
status: needs_input
copy_source: kanban task 218
brand_context_reference: marketing/brief-218
price_shown: none -- brief did not state an exact figure
invented_claims: none
open_question: >
  The brief says "starts at a low monthly price" for the headline offer. What
  exact figure should the page show? I will not publish a range.
```

## What was delivered while waiting

Everything that did not depend on the price:

```
pages: ["/offer: convert visitors from the campaign to a booked call"]
primary_action: book a call
states_built: [default, validation, submitting, success, failure]
form:
  destination: not configured
  client_validation: yes
  server_validation: yes
  personal_data_in_url: no
metadata: [title, description, canonical, og, twitter, favicon]
consent: no non-essential cookies used; analytics not yet added
responsive_checked: [375, 768, 1440]
```

| Accessibility check | Result |
|---|---|
| every control has a programmatic name | pass |
| one h1, heading order correct | pass |
| errors associated with their fields | pass |
| contrast at AA | pass |
| colour not the only signal | pass |
| keyboard reaches every control, focus visible | pass |
| reduced motion respected | pass |

The submission failure state was triggered deliberately and observed, not
assumed. A form with only a success path loses leads silently.

## Why the block matters

A range on a sales page is a support ticket and a trust problem. Marketing
owns the number; the developer builds the page. Asking one precise question
cost a few hours. Publishing "from $97-ish" would have cost more.

`form.destination` is `not configured` rather than pointed at a plausible
endpoint. Guessing where leads go is how leads disappear.
