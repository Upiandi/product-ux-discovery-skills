---
stage: 1
skill: problem-framing-validation
status: in-review
created: 2026-12-06
updated: 2026-12-06
primary_user: "Laundry pickup customer"
main_action: "Request a laundry pickup through Instagram DM"
methods_used:
  - The Mom Test
  - Five Whys
  - Jobs To Be Done, problem side
evidence_counts:
  user_fact: 30
  field_evidence: 0
  research: 0
  hypothesis: 10
---

# Problem Framing

## Problem Statement

The owner of a laundry pickup service takes orders through Instagram DM, and the chat thread is the only working record drivers use, so pickups are missed or sent to the wrong address. [USER-FACT] The owner also has to recreate the day's orders by hand every night, retyping them from the chat into a notebook. [USER-FACT] The problem, stated without naming any solution, is that an order given in a chat conversation is not a reliable pickup record for the drivers who must act on it or for the owner who must account for it. [USER-FACT]

## Business Context

The business is a laundry pickup service whose customers place orders through Instagram DM. [USER-FACT] It took about 120 orders in the last month. [USER-FACT] This problem matters now because failures are no longer private: two customers complained publicly. [USER-FACT] Whether those public complaints have already cost the business future customers is unknown. [HYPOTHESIS]

## Who Experiences It

- **The owner:** experiences the nightly retyping of every order into a notebook and owns the consequences when a pickup fails, including the two public complaints. [USER-FACT]
- **The drivers:** experience the working end of the problem, because they work from the chat thread and are the ones who miss a pickup or arrive at the wrong address. [USER-FACT]
- **Laundry pickup customers:** experience a pickup that does not happen or a driver sent to the wrong address after they placed an order in good faith. [USER-FACT]
- Candidate Primary User: the laundry pickup customer, exactly one, because the behaviour that must change starts with how their order is placed and recorded, and their pickup is the outcome every other actor works toward. [HYPOTHESIS]

## Frequency and Severity

The service took about 120 orders last month, and roughly 10 pickups were missed or went to the wrong address. [USER-FACT] That is a failure rate of roughly 8 percent of orders, calculated from the owner's own approximate figures. [USER-FACT] The owner retypes every order into a notebook at night, so the workaround cost is paid daily, on every order, not only on the ones that fail. [USER-FACT] Two customers complained publicly, which raises the severity beyond the failed pickups themselves because the failures are now visible to prospective customers. [USER-FACT] The cost of each failed pickup in refunds, redelivery trips, or lost customers was not provided, so the money severity cannot yet be stated. [HYPOTHESIS]

## Current Alternatives and Their Costs

- **The Instagram DM thread itself:** this is what drivers currently work from, and its cost is the problem itself, about 10 missed or wrong-address pickups in a month of about 120 orders. [USER-FACT]
- **The owner's memory of the chats:** part of how orders are tracked during the day, and it costs certainty, because nothing outside the owner's head confirms which orders exist. [HYPOTHESIS]
- **The nightly notebook:** the owner retypes every order into a notebook at night, which creates a second record but costs the owner's time every single night and still leaves drivers working from the chat during the day. [USER-FACT]

In Jobs To Be Done terms, when a customer's laundry is ready to be collected, the customer hires the DM conversation to get it picked up from the right address at the agreed time, so they do not have to think about it again. [HYPOTHESIS] The owner hires the notebook for a different job: to have one place where the day's orders can be accounted for after the fact. [USER-FACT] Neither job is being done reliably today, because the record both sides depend on is a conversation. [USER-FACT]

## Real Workflow Map

1. A customer sends an order through Instagram DM. [USER-FACT]
2. The order stays inside the chat thread, alongside whatever else the conversation contains. [USER-FACT]
3. Drivers work from the chat thread to carry out pickups. [USER-FACT]
4. On roughly 10 of last month's roughly 120 orders, the pickup was missed or the driver went to the wrong address. [USER-FACT]
5. At night, the owner retypes every order from the chats into a notebook, creating the only order record outside the chat, after the day's pickups are already over. [USER-FACT]

Five Whys on the missed and wrong-address pickups: the pickups failed because drivers work from the chat thread. [USER-FACT] Drivers work from the chat thread because it is where the orders arrive and no other record exists during the day. [USER-FACT] No other record exists during the day because the notebook is only written at night, after the pickups. [USER-FACT] The notebook is written at night because retyping is manual work the owner does once the day's orders are in. [USER-FACT] Root cause: the order of record during working hours is a chat thread, a record that was never designed to be worked from by drivers, and the only deliberate record is created too late to prevent the day's failures. [USER-FACT]

## Validation Verdict

WEAK. The problem looks real and recurring: the owner gave concrete past behaviour, about 120 orders last month with roughly 10 failed pickups, a workaround paid every night, and two public complaints. [USER-FACT] But every figure in this artifact comes from the owner's account alone. [USER-FACT] No field evidence was provided: no chat threads, no pages from the notebook, and no driver account of a missed pickup were shown, so the failure rate and the workflow map cannot yet be checked against the material they describe. [HYPOTHESIS] The missing evidence is named in Open Risks, and this verdict should be revisited, toward VALID or INVALID, once that material is seen.

## Methods Used

- The Mom Test (Rob Fitzpatrick, 2013): the material was treated as an interview about past behaviour, so the framing rests on last month's concrete orders, failures, and the nightly workaround, not on any wish for a future tool.
- Five Whys (Taiichi Ohno, 1988): run on the missed and wrong-address pickups, leading from drivers working from the chat thread to the root cause, that the only deliberate order record is created at night, after the failures it should prevent.
- Jobs To Be Done, problem side (Christensen et al., 2016): used to state the customer's job and the owner's job separately, which showed both jobs depend on one unreliable record, the conversation.

## Open Risks

- No field evidence has been seen yet: the Instagram DM threads, the notebook pages, and any record of the two public complaints should be reviewed before this verdict can move. [HYPOTHESIS]
- All volumes are approximate ("about 120", "roughly 10"), so the roughly 8 percent failure rate is an estimate built on estimates. [USER-FACT]
- The money cost of a failed pickup is unknown: refunds, repeat trips, and whether any customer stopped ordering were not provided. [HYPOTHESIS]
- No driver has been interviewed, so the workflow map shows the driver's steps only as the owner describes them. [HYPOTHESIS]
- No customer has been interviewed, so the customer's side of a failed pickup is inferred from the complaints, not heard directly. [HYPOTHESIS]
