---
stage: 2
skill: user-psychology-mapping
status: validated
created: 2026-12-06
updated: 2026-12-06
primary_user: "Cafe buyer (owner or purchasing staff of a small cafe)"
main_action: "Submit a wholesale bean reorder"
methods_used:
  - Fogg Behavior Model
  - Cognitive Load Theory
  - Mental Models and Conceptual Models
  - Principles of Persuasion, for trust and doubt only
evidence_counts:
  user_fact: 11
  field_evidence: 12
  research: 0
  hypothesis: 5
---
# User Psychology

## Primary User

The cafe buyer: the owner or purchasing staff member of a small cafe who keeps the cafe stocked with beans. [USER-FACT] This actor is primary because the behaviour that must change, how an order is placed and confirmed, is theirs, and because artifact 01 showed the buyer's uncertainty is where orders quietly die. [FIELD-EVIDENCE] The roastery owner and admin are Workflow Actors whose friction is mapped in artifact 01; they receive no journey of their own in this project.

## Mental Model

The buyer believes ordering works the way a conversation works: I told them, so they know, and if something were wrong they would ask me. [USER-FACT] In the buyer's model, the chat itself is the confirmation, and silence after an order means everything is fine. [HYPOTHESIS]

The actual model is different: an order only becomes real when the admin recaps it in the evening, stock is not known to anyone in real time, and silence usually means the message has not been read yet. [FIELD-EVIDENCE]

The gaps the UX must close:

- Gap 1, existence: the buyer cannot tell whether their order exists as a record, because nothing ever tells them. [FIELD-EVIDENCE]
- Gap 2, state: the buyer cannot tell what state an order is in, so they ask in chat and wait for a human memory to answer. [FIELD-EVIDENCE]
- Gap 3, stock: the buyer assumes that if a bean is offered, it can be shipped this week, while the roastery only learns its roasted stock by looking at sacks. [USER-FACT]

## Motivations

The buyer's progress, in their own terms, is a cafe that never has to tell a customer the usual beans are out. [USER-FACT] Assessed with the Fogg Behavior Model for the behaviour "place this week's reorder":

- **Motivation:** high and concrete; running out of the house bean costs the cafe sales the same day. [USER-FACT]
- **Ability:** low today. Ordering means composing a free-text message, remembering the usual quantities, asking about stock, and chasing a confirmation, usually during the cafe's own busy hours. [FIELD-EVIDENCE]
- **Prompt:** missing. Nothing reminds the buyer to order until the bag is nearly empty, which is why orders arrive late and urgent. [FIELD-EVIDENCE]

The behaviour fails on ability and prompt, not on motivation. A design that lectures buyers about the roastery's story would be solving the wrong element.

## Pain Points

- Not knowing whether an order was seen, which forces a follow-up message and a wait. [FIELD-EVIDENCE]
- Receiving the wrong quantity or roast level and discovering it at the cafe, in front of their own stock problem. [FIELD-EVIDENCE]
- Re-typing the same order composition every week from memory. [USER-FACT]
- Payment screenshots drifting apart from the orders they pay for, which makes both sides unsure what is settled. [FIELD-EVIDENCE]

## Cognitive Friction in the Real Workflow

Walking the workflow in artifact 01 with the buyer in view:

- Step 1, composing the order: the buyer must remember which beans, which roast level, and how many kilograms, with no list in front of them. [USER-FACT]
- Step 2, waiting: the buyer must hold an open question in memory for hours or days, whether the order exists at all. [HYPOTHESIS]
- Step 5, stock uncertainty: the buyer cannot plan a menu or a promotion because availability is unknowable when they order. [USER-FACT]
- Step 7, payment: the buyer must later match their own transfer to an order with no shared reference number to match against. [FIELD-EVIDENCE]

## Doubts and Trust Triggers

- Doubt: "Will they get this order right this time?" The honest answer is a visible order record with the exact items, quantities, and roast levels the buyer submitted, which the buyer can check. Principle: consistency and commitment, from Cialdini, answered with the buyer's own submitted record, not with claims. [FIELD-EVIDENCE]
- Doubt: "Are the beans fresh, or old stock?" The roastery roasts to order twice a week and can show a roast date per batch; that date is real proof the business already has. [USER-FACT]
- Doubt: "Is this roastery too small to rely on?" The owner can name the cafes she supplies and how long she has supplied them, but she has not asked those cafes for permission to be named, so this proof is not yet usable. Recorded as an open risk below, not written as proof anywhere in this dossier. [USER-FACT]

## Decision Triggers

- The bag running low is the natural trigger, and today it fires too late; a reorder prompt tied to the buyer's usual weekly rhythm would fire earlier. Whether buyers accept such a prompt is untested. [HYPOTHESIS]
- A confirmation that answers back immediately, with items and a delivery day, closes the order in the buyer's mind and stops the follow-up chase. [FIELD-EVIDENCE]
- Seeing the roast date at the moment of ordering turns freshness from a hope into a checked fact, which buyers of a house bean care about because their own customers taste the difference. [USER-FACT]

## Methods Used

- Fogg Behavior Model (B.J. Fogg, 2020): used to show the ordering behaviour fails on ability and prompt, not motivation, which redirects the whole design effort.
- Cognitive Load Theory (John Sweller, 1988): used to walk the workflow and mark what the buyer must remember or reconstruct at each step.
- Mental Models and Conceptual Models (Don Norman, 2013): used to state the conversational model the buyer holds against the recap-based model that actually runs, and to list the three gaps.
- Principles of Persuasion, for trust and doubt only (Robert B. Cialdini, 2021): used only to match each doubt to real proof the business has, and to refuse proof it does not have.

## Open Risks

- The buyer's belief that silence means confirmation is inferred from behaviour and the owner's account, not from a buyer interview; it stays a hypothesis until a buyer confirms it. [HYPOTHESIS]
- Named-cafe social proof cannot be used until the owner collects permission; the journey in artifact 04 must not depend on it.
- Buyer acceptance of a reorder prompt is untested and is not load-bearing for the strategy. [HYPOTHESIS]
