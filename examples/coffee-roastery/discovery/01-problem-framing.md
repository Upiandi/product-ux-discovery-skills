---
stage: 1
skill: problem-framing-validation
status: validated
created: 2026-12-06
updated: 2026-12-06
primary_user: "Cafe buyer (owner or purchasing staff of a small cafe)"
main_action: "Submit a wholesale bean reorder"
methods_used:
  - The Mom Test
  - Five Whys
  - Jobs To Be Done, problem side
evidence_counts:
  user_fact: 15
  field_evidence: 11
  research: 0
  hypothesis: 6
---
# Problem Framing

## Problem Statement

Small cafes that buy beans wholesale from Kopi Kala Roastery place their orders inside ordinary WhatsApp chats, where orders are buried under other messages, recapped by hand, and sometimes shipped wrong or not at all. [USER-FACT] The problem is the ordering process, stated here without naming any solution: an order stated in a chat is not a reliable record for either side. [FIELD-EVIDENCE]

## Business Context

Kopi Kala Roastery is a small roastery selling roasted beans to households at a market stall and wholesale to 23 small cafes in its city. [USER-FACT] Wholesale is the larger and steadier revenue, and the owner wants it to grow without hiring a second admin. [USER-FACT] The owner stated that she currently spends her own evenings repairing ordering mistakes instead of roasting or visiting cafes. [USER-FACT]

## Who Experiences It

- **The owner, Rani:** experiences the cost of every failed order, in refunds, replacement shipments, and lost cafes. [USER-FACT]
- **The part-time admin, Dimas:** experiences the daily friction; he recaps chat orders into a spreadsheet after his other job, three evenings a week. [USER-FACT]
- **Cafe buyers:** the owners or purchasing staff of the 23 cafes, who experience the uncertainty of not knowing whether their order was seen, confirmed, or shipped correctly. [FIELD-EVIDENCE]
- Candidate Primary User: the cafe buyer, because the ordering behaviour that must change is theirs, and the later stages design their journey. [HYPOTHESIS]

## Frequency and Severity

The roastery receives about 35 wholesale orders per month through WhatsApp. [USER-FACT] In the month reviewed together, 6 of those orders went wrong: 2 were never seen in the chat, 2 shipped with the wrong quantity, 1 shipped with the wrong roast level, and 1 was delivered four days late because its recap was missed. [FIELD-EVIDENCE] The owner estimates each wrong order costs between 150,000 and 400,000 rupiah in replacements, courier fees, and discounts given as apology. [USER-FACT] Two cafes stopped ordering in the last quarter, and the owner believes ordering friction was part of both decisions, although she could not show evidence for the second one. [HYPOTHESIS]

## Current Alternatives and Their Costs

- **WhatsApp chat, the current default:** free and familiar, but an order is one message among hundreds, with no confirmation state, no stock information, and no single place to check what was agreed. [FIELD-EVIDENCE]
- **A shared spreadsheet recap, maintained by the admin:** gives the roastery a record, but it is always hours behind the chat, depends on one person reading every message, and the cafes never see it. [USER-FACT]
- **Phone calls for urgent orders:** fast for one order, but leave no record at all and interrupt roasting work. [USER-FACT]
- **A large marketplace storefront, tried for one month:** brought fees the owner judged too high for wholesale margins and buyers who wanted one bag, not the regular bulk buyers she serves. [USER-FACT]

In Jobs To Be Done terms, the cafe buyer hires the chat to make one job happen: keep my cafe stocked with the beans my customers expect, without running out and without spending my morning on ordering. [HYPOTHESIS] The roastery hires the spreadsheet for a different job: know exactly what to roast, pack, and ship tomorrow. [USER-FACT] The two jobs share one unreliable record, which is the heart of the problem.

## Real Workflow Map

1. A cafe buyer sends an order as free text in WhatsApp, in whatever format they like, sometimes with a photo of an empty bag. [FIELD-EVIDENCE]
2. The message waits in the same chat as price questions, small talk, and payment screenshots. [FIELD-EVIDENCE]
3. In the evening, the admin scrolls the day's chats and types each order into the spreadsheet from memory of the chat layout. [USER-FACT]
4. The owner reads the spreadsheet in the morning and roasts and packs against it. [USER-FACT]
5. Stock is checked by looking at the green-bean sacks; nobody records roasted stock per variant. [FIELD-EVIDENCE]
6. The buyer asks in chat whether the order is coming; the owner answers from memory or by asking the admin. [FIELD-EVIDENCE]
7. Payment confirmation arrives as a screenshot in the same chat, detached from the order it pays for. [FIELD-EVIDENCE]

Five Whys on the most expensive symptom, a wrong-quantity shipment: the quantity was wrong because the recap copied the earlier message in a thread where the buyer had corrected it below; the correction was missed because the admin reads quickly in the evening; he reads quickly because three days of chats accumulate between his sessions; they accumulate because recap is a part-time evening task; and it is part-time because the business has no ordering record that maintains itself. Root cause: the order of record lives in a chat stream that was never designed to be one. [FIELD-EVIDENCE]

## Validation Verdict

VALID. The problem is evidenced in the business's own chats and recap sheet, recurs weekly, costs money and at least one customer relationship, and both sides of the workflow feel it. [FIELD-EVIDENCE] The one claim that stays unproven, that ordering friction caused the second cafe to leave, is recorded below as an open risk and is not load-bearing for this verdict. [HYPOTHESIS]

## Unchecked Assumptions and Smallest Tests

- **Unchecked assumption:** Whether ordering friction caused the second cafe to leave, and whether cafe buyers will switch away from WhatsApp chat for routine reorders (noted in Open Risks; could not be checked because no buyers were interviewed directly in stage 1). **What breaks if wrong:** Building a partner ordering portal that buyers ignore while continuing to message orders in WhatsApp.
- **Smallest pre-code test:** Run 15-minute *The Mom Test* interviews with 3–5 existing cafe buyers about their last three bean reorders (where they were, what went wrong, and what they hate about re-ordering) plus a 2-week pinned structured-order template in WhatsApp; **pass signal:** at least 3 buyers report the same friction and adopt the structured format without reminders.

## Methods Used

- The Mom Test (Rob Fitzpatrick, 2013): the owner interview asked about the last month of real orders, not about whether she would like an ordering tool, which is what produced the concrete failure list in this artifact.
- Five Whys (Taiichi Ohno, 1988): run on the wrong-quantity shipment to separate the root cause, a chat used as the order of record, from its symptoms.
- Jobs To Be Done, problem side (Christensen et al., 2016): used to state the buyer's job and the roastery's job separately, which exposed that both jobs depend on one unreliable record.

## Open Risks

- The claim that ordering friction caused the second cafe to leave is unproven and stays out of the strategy's foundations. [HYPOTHESIS]
- Order volume and failure counts come from one month reviewed together; a longer period may change the severity picture. [USER-FACT]
- Whether buyers will move their ordering behaviour away from chat at all is unknown at this stage and is tested as a psychology question in artifact 02, not assumed here. [HYPOTHESIS]
