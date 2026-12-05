---
stage: 4
skill: psych-driven-journey-ia
status: in-review
created: 2026-12-06
updated: 2026-12-06
primary_user: "Busy office worker"
main_action: "Book a laundry pickup"
methods_used:
  - Journey Mapping
  - Information Architecture
  - Hick's Law
  - Card Sorting, IA validation option
evidence_counts:
  user_fact: 18
  field_evidence: 0
  research: 0
  hypothesis: 7
---

# Journey and Information Architecture

## Primary Journey

One journey, one persona, one goal: a busy office worker books a laundry pickup. The journey is built on the value proposition chosen by the owner: "Your pickup is confirmed the moment you book it, with the driver and time window visible." [USER-FACT] The main action is booking a laundry pickup. [USER-FACT]

| Step | User action | Doubt reduced | Proof used | Content needed |
| --- | --- | --- | --- | --- |
| 1 | Arrives at the site and checks whether pickups cover their area and fit around work hours | "Is this service for someone like me, and does it operate when I am available?" | The service area and pickup time windows the business itself publishes [USER-FACT] | Service area list, pickup hours and time windows |
| 2 | Reviews the laundry services and what each one costs | "What will this actually cost me, and is my kind of laundry covered?" | The business's own price list per service [USER-FACT] | Services grouped by type, price per service, what is and is not accepted |
| 3 | Chooses a pickup time window | "Can I hand over my laundry without it clashing with my workday?" | The actual available time windows shown at booking, as promised in the chosen value proposition [USER-FACT] | Available time windows, grouped so they can be scanned quickly |
| 4 | Enters the pickup details: address, contact, and handover instructions | "How much of my time and information does this take?" | GAP for the time cost: nothing yet proves the form is short, so the design must keep it to the fields the pickup genuinely needs and show progress; the requirement is recorded under Content Requirements rather than claimed as proven | Pickup form with only the fields needed to complete a pickup, progress indication |
| 5 | Reviews the booking summary before submitting | "Am I committing to the right service, time, and price?" | The itemised summary of the chosen services, time window, and price, generated from the user's own selections [USER-FACT] | Booking summary with services, time window, address, and total price |
| 6 | Submits the booking and receives the confirmation with the driver and time window visible | "Will the driver actually show up in that window?" | GAP: the confirmation shows the assigned driver and the time window, as the chosen value proposition promises [USER-FACT], but the business has no proof of reliability yet, no reviews and no guarantee it can honestly state [USER-FACT]. The confirmation is a commitment the business makes, not evidence that it is kept, so this step's core doubt is unanswered | Confirmation showing booking reference, driver, and time window; a contact route if the driver is late |

The moment of highest doubt is step 6, submitting the booking. The doubt there is about reliability, and it is the one doubt this business currently cannot answer with real proof.

## Information Architecture

- **Organisation:** the site is organised around the jobs the Primary User arrives with, in the order they arise: book a pickup, check services and prices, see or change an existing booking, and get help. This follows the office worker's goal-driven mental model, deciding and booking quickly around a work schedule, rather than the laundry's internal organisation of washing, sorting, and delivery operations. [HYPOTHESIS]
- **Labelling:** labels use the words a customer would use for their own task: "Book a pickup", "Services and prices", "My bookings", "Change or cancel", "Help". Internal terms such as processing stages or route management are not used as navigation labels. The exact wording is an assumption until it is validated with real users, as recorded in Open Risks. [HYPOTHESIS]
- **Navigation:** three main sections carry the whole journey: Book a Pickup (steps 1, 3, 4, and 5), Services and Prices (step 2), and My Bookings (step 6 and the returning visitor case). A persistent booking action stays visible outside the booking flow, and inside the flow the user can always see which step they are on and what remains.
- **Search:** not provided. The content volume is small, three main sections and a short service list, so search would add a system nobody needs at this size. [HYPOTHESIS]
- **Hick's Law applied:** at step 2, services are grouped into a small number of categories by the kind of laundry instead of one long flat list, because similar services listed together are the choices a time-pressed user cannot easily tell apart. At step 3, time windows are grouped into parts of the day rather than presented as a long list of individual slots. In both cases the grouping reduces the number of simultaneous choices without hiding the booking action the user came for.

Every main section traces back to a journey step: Book a Pickup serves steps 1, 3, 4, and 5; Services and Prices serves step 2; My Bookings serves step 6 and the returning visitor; Help supports every step where the user needs a human, above all when a pickup goes wrong.

## Edge Cases

### Not Ready to Act

What happens: the visitor checks prices, service area, and time windows, then leaves without booking, most likely because the need is not urgent yet or the schedule does not fit this week. [HYPOTHESIS] What the user feels: no pressure to commit, but also no reason to remember this service over any other. What the design must provide: prices, service area, and time windows fully visible without starting a booking, and a low-effort way back, such as the booking page being reachable in one step when they return. No discount or urgency claim may be invented for this case, because the business has offered none. [USER-FACT]

### Price Objection

What happens: the visitor reaches the price list or the booking summary and judges the service too expensive against doing laundry themselves or another service. What the user feels: the price is only acceptable if the time saved is obvious. What the design must provide: the full price per service before booking starts, the total in the summary before submission (step 5), and the services described in terms of what is handed back ready to use, so the comparison is made on the whole offer and not on a bare number. No discount, promotion, or price-match promise may be shown, because the business has stated none. [USER-FACT]

### Trust Not Yet Built

What happens: a first-time visitor is willing to book but hesitates at submission, because handing clothes to a service they have never used is the step where trust is spent. What the user feels: the doubt from step 6 in its strongest form, "will the driver actually show up, and will my laundry come back?" What the design must provide: everything verifiable the business can honestly show at the point of booking, namely the named driver and time window on the confirmation [USER-FACT], a booking reference, and a direct contact route if something goes wrong. It must not provide reviews, ratings, guarantees, or customer counts, because the business has none it can honestly state. [USER-FACT] This case is only partially designed: the operational transparency above reduces the doubt but does not answer it, and the unanswered remainder is recorded in Open Risks as a gap the gate will treat as a blocking issue.

### Returning Visitor

What happens: a customer who has booked before returns to book again, or to see, change, or cancel the existing booking. What the user feels: the second booking should be faster than the first; re-entering the same address and details feels like the service forgot them. What the design must provide: My Bookings showing the existing booking's state, a rebook path that starts from the previous booking's details, and stored address and handover instructions with an edit path. Whether repeat booking is actually common for this service is untested. [HYPOTHESIS]

## Content Requirements

| Page or section | Journey step | Job | Proof it must carry | Provided by |
| --- | --- | --- | --- | --- |
| Service area and pickup hours | 1 | Confirm the service fits the user's area and schedule | The actual service area and operating windows [USER-FACT] | Business owner |
| Services and prices | 2 | Let the user judge coverage and cost before booking | The real price list per service [USER-FACT] | Business owner |
| Booking flow: time window, details, summary | 3 to 5 | Carry the user to submission with no surprises | Available time windows and an itemised summary from the user's own selections [USER-FACT] | Business owner (windows), system (summary) |
| Booking confirmation | 6 | Close the booking in the user's mind | Booking reference, named driver, and time window [USER-FACT] | System, wording approved by the owner |
| Reliability proof for the confirmation and trust moments | 6, Trust Not Yet Built | Answer "will they actually show up?" | None exists: no reviews and no guarantee the business can honestly state [USER-FACT] | Nobody can provide this yet; see Open Risks |
| My bookings | 6, Returning Visitor | Show booking state and support rebooking | The customer's own booking record | System |

## Methods Used

- Journey Mapping (Nielsen Norman Group, including Kate Kaplan, "When and How to Create Customer Journey Maps", 2016): one persona, one scenario, one goal, with the doubt and the proof recorded at every step and the highest-doubt step, step 6, marked.
- Information Architecture (Peter Morville and Louis Rosenfeld, *Information Architecture: For the Web and Beyond*, 4th edition, 2015): the organisation, labelling, navigation, and search decisions were made deliberately and each main section is traced to a journey step.
- Hick's Law (W.E. Hick, 1952, and R. Hyman, 1953): applied at the service list and the time window choice, grouping similar options so a time-pressed user faces fewer simultaneous decisions.
- Card Sorting, IA validation option (Donna Spencer, 2009): recommended, not run. The service grouping and labels above rest on assumptions about how office workers group laundry services, and only real participants can settle them. Its results are not simulated anywhere in this artifact.

## Open Risks

- **GAP, blocking:** step 6's core doubt, whether the driver will actually arrive in the promised window, has no honest proof. The business has no reviews and no guarantee it can state. [USER-FACT] The gate will treat an unanswered core doubt as a blocking issue. Until the business can produce real reliability evidence, for example records of completed pickups it can truthfully cite or a guarantee it is genuinely prepared to honour, this journey cannot fully answer its own main doubt, and no design work in this stage can substitute for that evidence.
- **GAP, form length:** step 4 assumes the pickup form can stay short; nothing yet proves how many fields the business operationally requires, so the form's time cost is unproven.
- The service grouping and navigation labels rest on hypotheses about the Primary User's mental model. [HYPOTHESIS] Card sorting with real office workers is recommended before the build to validate both; it has not been run.
- Repeat booking behaviour is assumed, not evidenced, so the rebook path in My Bookings may be over-built relative to real demand. [HYPOTHESIS]
