---
stage: 4
skill: psych-driven-journey-ia
status: validated
created: 2026-12-06
updated: 2026-12-06
primary_user: "Cafe buyer (owner or purchasing staff of a small cafe)"
main_action: "Submit a wholesale bean reorder"
methods_used:
  - Journey Mapping
  - Information Architecture
  - Hick's Law
evidence_counts:
  user_fact: 9
  field_evidence: 8
  research: 0
  hypothesis: 2
---
# Journey and Information Architecture

## Primary Journey

| Step | User action | Doubt reduced | Proof used | Content needed |
| --- | --- | --- | --- | --- |
| 1 | Opens the partner ordering page from the saved link on their phone | "Is this the right place, and is it for cafes like mine?" | The page names wholesale partner ordering and shows the roastery's name and city, matching the relationship the buyer already has [USER-FACT] | Partner-only headline, roastery identity |
| 2 | Scans the bean catalogue with per-variant stock and next roast day | "Can they actually ship what I need this week?" | Live stock per variant and the next roast day, maintained by the admin from the roast schedule [FIELD-EVIDENCE] | Catalogue with stock, roast day, bag sizes, wholesale prices |
| 3 | Starts a reorder from their usual order | "Do I have to type all of this again?" | Their previous order is shown as the starting point, editable, because the record now exists [FIELD-EVIDENCE] | Usual-order summary with edit controls |
| 4 | Adjusts quantities and roast levels, sees the total | "What exactly am I committing to, and what will it cost?" | An itemised order summary with quantities, roast levels, and the total price, visible before submitting [USER-FACT] | Order summary, price calculation |
| 5 | Submits the reorder | "Did that actually go through?" | The submission returns an order reference and a delivery day immediately, on screen [FIELD-EVIDENCE] | Confirmation with order reference and delivery day |
| 6 | Receives the same confirmation in WhatsApp | "If I lose the page, where is my proof?" | The identical order reference and summary arrive in the channel the buyer already trusts, so the record and the chat finally agree [FIELD-EVIDENCE] | WhatsApp confirmation message using the order reference |
| 7 | Pays by transfer and quotes the order reference | "Will they match my payment to my order?" | The reference on the confirmation is the same one the roastery uses in its records, closing the matching gap from artifact 02 [FIELD-EVIDENCE] | Payment instructions carrying the order reference |

No step is marked GAP. The one proof the business could not supply, named-cafe social proof, is not used anywhere in this journey, by design from artifact 02.

## Information Architecture

- **Organisation:** beans are grouped the way buyers think about them, by their role in the cafe (house blend, single origins, decaf), not by the roastery's internal sack inventory. [USER-FACT]
- **Labelling:** labels use buyer language from the chats: "usual order", "roast day", "bags left this week", rather than internal terms such as SKU or batch code. [FIELD-EVIDENCE]
- **Navigation:** three top-level areas only, Order, My Orders, and Prices and Roast Days, because the buyer arrives with one job; Hick's Law was applied here and at step 2, where variants are grouped under the three role groups instead of one long list. [HYPOTHESIS]
- **Search:** not provided. With three areas and a short catalogue, search would add a system nobody needs at this volume. [USER-FACT]

Every main section traces to a journey step: Order serves steps 2 to 5, My Orders serves steps 5 to 7 and the repeat user case, and Prices and Roast Days serves step 2 and the cost/switching resistance case.

## Edge Cases

### Incomplete Input or Interrupted Workflow

A buyer who opens the page to check prices or roast days, but is not ordering today, can see everything except submission without an account step blocking them, and the page states the order deadline for the next roast day, so the visit still ends in a decision about timing. [USER-FACT] What the design must provide: public prices and roast days for partners, and the deadline stated in plain words.

### Cost, Effort, or Switching Resistance

A buyer comparing against a distributor sees the wholesale price beside the roast date and the per-bag breakdown, so the comparison is made on freshness and record reliability, the differentiation from artifact 03, and not on a bare number. [USER-FACT] What the design must provide: per-bag and per-kilogram prices shown together, with no discount invented for this case; the roastery offers none and the journey may not imply one. [USER-FACT]

### Trust or Data Accuracy Doubt

A new cafe partner, ordering for the first or second time, sees the roast schedule, the delivery day promise, and a small first order is allowed, because the roastery's minimum is one bag, not a bulk commitment. [USER-FACT] What the design must provide: the one-bag minimum stated at step 2, and the confirmation record from step 5 doing the trust work that named-cafe proof cannot yet do.

### Repeat User and Integration Failure Recovery

A returning buyer lands on My Orders, sees the state of the last order and the reorder starting point from step 3, and is never asked to re-enter cafe details the roastery already has. [FIELD-EVIDENCE] If the WhatsApp confirmation dispatch fails or is delayed, the on-screen order reference from step 5 remains the source of truth so the buyer and admin can still match the order and payment. What the design must provide: order history with states, stored cafe details with an edit path, and an on-screen order reference fallback when WhatsApp delivery fails.

## Content Requirements

| Page or section | Journey step | Job | Proof it must carry | Provided by |
| --- | --- | --- | --- | --- |
| Partner ordering home | 1 | Confirm this is the right place | Roastery identity and partner-only framing | Owner |
| Catalogue | 2 | Choose beans with confidence | Stock per variant and next roast day, updated after each roast day | Admin, from the roast schedule |
| Reorder and summary | 3 to 5 | Submit an accurate order fast | Previous order as the starting point, itemised totals | System record, checked by admin |
| Confirmation | 5 to 7 | Close the order in the buyer's mind | Order reference, items, delivery day, payment instructions with the reference | System, wording approved by owner |
| Prices and Roast Days | 2, price objection | Answer cost and freshness doubts | Current wholesale price list and the roast calendar | Owner |

## Methods Used

- Journey Mapping (Nielsen Norman Group, 2016): one persona, one scenario, one goal, with the doubt and the proof recorded at every step and the highest-doubt steps, 2 and 5, given the strongest proof.
- Information Architecture (Morville and Rosenfeld, 2015): the organisation, labelling, navigation, and search decisions were made deliberately and traced to journey steps.
- Hick's Law (Hick, 1952): applied to the navigation, cut to three areas, and to the catalogue, grouped by role instead of listed flat.

## Open Risks

- Card sorting was recommended for the catalogue grouping, because buyers may group beans by origin rather than by cafe role; it has not been run, and the grouping in this artifact rests on chat language instead. [FIELD-EVIDENCE]
- Whether buyers accept a reorder prompt tied to their weekly rhythm remains untested and is not used in this journey. [HYPOTHESIS]
- Stock accuracy depends on the admin updating after each roast day; the journey's strongest proof is also its most fragile input. [USER-FACT]
