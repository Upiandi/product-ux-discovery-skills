---
stage: 3
skill: business-ux-strategy
status: draft
created: 2026-12-06
updated: 2026-12-06
primary_user: "Busy office worker who orders laundry pickup"
main_action: "Book a laundry pickup"
methods_used:
  - Positioning
  - Value Proposition Canvas
  - The Four Product Risks, strategy check
evidence_counts:
  user_fact: 0
  field_evidence: 20
  research: 0
  hypothesis: 3
---

# Business and UX Strategy

## Business Goal and Success Metric

The business goal is to make laundry pickup ordering reliable enough that orders placed with this service stop being missed or sent to the wrong address. [FIELD-EVIDENCE] Today roughly 10 of about 120 monthly pickups are missed or misaddressed, and the owner retypes the day's Instagram DM orders into a notebook every night, so the order record depends on one manual step at the end of a long day. [FIELD-EVIDENCE] The one success metric is the number of missed or misaddressed pickups per month, against that baseline of roughly 10 out of 120. [FIELD-EVIDENCE] No target value for that metric was stated in artifacts 01 or 02, so no target is invented here; the owner sets the target when she chooses the value proposition below.

## Value Proposition Options and the Chosen One

Positioning components, worked through before any option was written, following Dunford:

- **Competitive alternatives:** doing her laundry herself on weekends, a walk-in laundry near her office that offers no pickup, and a larger app-based competitor with higher prices. [FIELD-EVIDENCE]
- **Unique attributes:** this service collects from the customer's own address, which the walk-in alternative does not, and it is not the higher-priced app competitor. [FIELD-EVIDENCE] Its current ordering channel is a personal Instagram DM conversation rather than an app. [FIELD-EVIDENCE]
- **Value those attributes enable:** the customer keeps clean work clothes available without spending her weekend on laundry or carrying it to a shop. [FIELD-EVIDENCE]
- **Customers who care most:** busy office workers whose work clothes cannot run out during the working week. [FIELD-EVIDENCE]
- **Market category:** a laundry pickup service for busy office workers, not a laundry marketplace and not a self-service laundromat. [FIELD-EVIDENCE]

Three options derived from these components:

- **Option A, certainty first:** "A pickup that is confirmed, to the address you already gave us." Trade-off: it leads with reliability rather than price or speed, so it wins on trust and repeat ordering but gives a price-shopping first-time customer less to grab onto.
- **Option B, time back first:** "Hand over the laundry, get your weekend back." Trade-off: it speaks to the weekend burden, but doing laundry herself is the alternative she already tolerates, and this headline says nothing about the two pains artifact 02 actually evidences.
- **Option C, app convenience without app prices:** "Pickup ordering as easy as the big app, without the big app's prices." Trade-off: it invites direct price comparison with a larger competitor, and no price pain appears in artifact 02, so it competes on ground the evidence does not support.

Checked with the Value Proposition Canvas against artifact 02: the customer's job is keeping clean work clothes available, her pains are uncertainty about whether a pickup is confirmed and re-typing her address on every order, and her gain is never running out of clean work clothes. [FIELD-EVIDENCE] Option A relieves both evidenced pains directly, because a confirmed booking and a remembered address are what it promises. Option B relieves the weekend burden but leaves both evidenced pains untouched, and those pains are named here as knowingly unaddressed if Option B is chosen. Option C addresses a price pain that artifact 02 does not evidence, and leaves the confirmation pain untouched.

**Chosen: none yet.** No option is marked chosen, because choosing is the human's decision, not the agent's. This artifact stays in `draft`, and stage 4 may not start, until the owner chooses an option and the choice and its date are recorded here.

## Differentiation

- **Against doing laundry herself on weekends:** this offer collects the laundry from her address instead of consuming her weekend, which matters to her because her motivation is never running out of clean work clothes, not saving the service fee. [FIELD-EVIDENCE]
- **Against the walk-in laundry near her office:** this offer picks up, while the walk-in offers no pickup, so she does not have to carry laundry to and from a shop around her working day. [FIELD-EVIDENCE]
- **Against the larger app-based competitor:** this offer is the lower-priced alternative to that competitor, and the strategy's Option A promises a confirmed booking to a remembered address, which answers the two pains she actually has rather than competing on app features. [FIELD-EVIDENCE]

## Offer and Main Action

The offer: a laundry pickup service for busy office workers, ordered through a booking page instead of an Instagram DM thread, in which a booking is confirmed and the customer's address is remembered for the next order instead of being re-typed every time. [FIELD-EVIDENCE] Terms not present in artifacts 01 or 02, including prices, turnaround time, and pickup windows, are not stated here and must be supplied by the owner before any build; inventing them would break this repository's evidence rules.

The one main action for the whole journey is: **book a laundry pickup**. [FIELD-EVIDENCE]

## Anti-Scope

- No native mobile app in this version; the larger app competitor owns that ground, and nothing in artifacts 01 or 02 shows the Primary User asking for one.
- No marketplace that aggregates other laundry services; this is one service's own booking channel, and becoming a platform would dissolve the positioning above.
- No live courier or driver tracking; the evidenced pain is whether the pickup is confirmed at all, and promising live tracking would commit the owner to operations she does not currently run. [FIELD-EVIDENCE]
- No subscription or membership scheme in this version; repeat behaviour is not yet evidenced strongly enough to design recurring plans around it. [HYPOTHESIS]

## Hypothesis Risks

The Four Product Risks check:

- **Value:** the pains are evidenced, but the strategy assumes the Primary User will move her ordering from an Instagram DM conversation to a booking page when confirmation and a remembered address are offered there. [HYPOTHESIS] If that assumption is wrong, and she simply prefers chatting, the value proposition fails no matter which option is chosen, because none of the options can deliver confirmation inside a DM thread the owner still retypes by hand at night. [FIELD-EVIDENCE]
- **Usability:** the booking must be quicker than sending a DM and must never ask for the address twice; a long booking form would recreate the re-typing pain inside the new channel instead of relieving it. [FIELD-EVIDENCE]
- **Feasibility:** confirmed bookings and remembered addresses require the owner to work from one order record; today that record is a notebook rewritten nightly, so if the notebook habit continues in parallel, the confirmation the customer receives may still not match what the owner acts on. [FIELD-EVIDENCE]
- **Viability:** roughly 10 failures in 120 monthly pickups is the evidenced cost of the current process, in lost or mishandled orders. [FIELD-EVIDENCE] Whether the recovered orders justify building and maintaining a booking page cannot be judged from artifacts 01 or 02, because they contain no pricing or margin figures. [HYPOTHESIS]

Hypotheses this strategy depends on, stated plainly: the load-bearing one is the channel-move assumption in the Value risk above. The value proposition options themselves rest on the evidenced pains in artifact 02, not on a hypothesis. If the channel-move assumption is wrong, what breaks is the entire offer format: the service would need confirmation and address memory inside the chat channel instead of on a booking page, and this strategy would need to be rewritten around that.

## Methods Used

- Positioning (April Dunford, *Obviously Awesome*, 2019): the five components were worked through first, using the real alternatives from artifact 01, which is why the three options differ in substance rather than only in wording.
- Value Proposition Canvas (Alexander Osterwalder and co-authors, *Value Proposition Design*, Strategyzer, 2014): used to check each option against the job, pains, and gains in artifact 02; it is what exposed Option B and Option C as leaving the evidenced pains unaddressed.
- The Four Product Risks, strategy check (Marty Cagan, *Inspired*, 2017): used as the closing checklist for value, usability, feasibility, and viability, with the channel-move assumption recorded honestly as the riskiest answer.
