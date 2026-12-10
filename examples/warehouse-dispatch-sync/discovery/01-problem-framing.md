---
stage: 1
skill: problem-framing-validation
status: validated
created: 2026-12-08
updated: 2026-12-08
primary_user: "Warehouse Dispatch Lead (shift coordinator assigning daily truck loads)"
main_action: "Confirm and lock a validated daily dispatch manifest synced to driver manifests and ERP order status"
methods_used:
  - The Mom Test
  - Five Whys
  - Jobs To Be Done, problem side
  - Service Blueprint
evidence_counts:
  user_fact: 6
  field_evidence: 6
  research: 0
  hypothesis: 1
---
# Problem Framing

## Problem Statement

Warehouse Dispatch Leads at Nusantara Cold-Chain Distribution lose 60–90 minutes every morning re-keying confirmed sales orders from an accounting ERP export into a shared Excel sheet and driver WhatsApp threads, resulting in missed, duplicated, or wrong-quantity cold-chain deliveries when late ERP edits occur. [USER-FACT] [FIELD-EVIDENCE]

## Business Context

Nusantara Cold-Chain Distribution operates 14 refrigerated vans across 3 hubs, delivering roughly 210 orders per week to restaurants and supermarkets. [USER-FACT] Spoilage and re-delivery penalties on missed cold-chain drops directly erode hub margins, and the operations manager is considering custom software to stop manual errors before adding 4 more vans next quarter. [USER-FACT]

## Who Experiences It

- **Warehouse Dispatch Lead (Primary User):** coordinates the 05:30–07:00 morning loading window, splits orders across vans, and resolves discrepancies when drivers or sales admins report changes. [USER-FACT]
- **Sales Admin:** enters and occasionally edits customer orders in the accounting ERP up to 06:15. [USER-FACT]
- **Drivers:** receive load lists via WhatsApp and load trucks at the bay. [FIELD-EVIDENCE]
- **Finance Clerk:** reconciles signed delivery notes against ERP invoices at day end. [USER-FACT]

## Frequency and Severity

Two weeks of dispatch logs and WhatsApp threads reviewed during discovery showed 9 failed or disputed deliveries out of approximately 420 orders (about 2.1%): 4 missed stops, 3 wrong-quantity loads caused by uncommunicated ERP edits, and 2 duplicate loads when two dispatchers copied overlapping rows. [FIELD-EVIDENCE] Each re-delivery or spoiled cold-chain crate is estimated by the operations manager to cost between IDR 450,000 and IDR 1,200,000 in fuel, overtime, and write-offs. [HYPOTHESIS]

## Current Alternatives and Their Costs

- **Accounting ERP CSV Export + Shared Excel Sheet:** free to run, but creates a static snapshot at 05:30 that misses any ERP edit made afterward and requires manual column reformatting. [FIELD-EVIDENCE]
- **Driver WhatsApp Group Messages:** zero training cost and fast for ad-hoc voice notes, but load lists scroll out of view and late edits posted as follow-up messages are missed during bay loading. [FIELD-EVIDENCE]

## Real Workflow Map

Using **Service Blueprint** across frontstage, backstage, and supporting systems:

1. **Sales Admin enters order (Backstage / Accounting ERP):** Orders are saved in the ERP database; no automatic notification is sent to the warehouse when an order is revised after 05:30.
2. **Dispatch Lead exports CSV (Frontstage / ERP -> Excel):** At 05:30, the Dispatch Lead exports open orders to CSV and manually pastes rows into the hub's dispatch Excel workbook.
3. **Dispatch Lead assigns trucks & sends WhatsApp (Frontstage -> Driver):** After sorting rows by zone, the Dispatch Lead copies each driver's subset into the WhatsApp group as plain text.
4. **Driver loads van & reconciles (Frontstage / Loading Bay):** Drivers load against the WhatsApp text; Finance later reconciles paper delivery notes against the ERP, discovering mismatches only after trucks have departed. [FIELD-EVIDENCE]

**Five Whys on wrong-quantity deliveries:**
1. Why did the truck leave with 12 cartons instead of 15? Because the driver's WhatsApp list said 12.
2. Why did the WhatsApp list say 12? Because the Dispatch Lead copied it from the 05:30 Excel snapshot.
3. Why did the Excel snapshot not match the ERP? Because Sales Admin updated the ERP order at 05:55 without re-exporting.
4. Why was the ERP edit not reflected in dispatch? Because the ERP and the dispatch sheet have no live link or revision alert.
5. **Root cause:** Dispatch runs on a manually copied, unlinked static snapshot with no revision handoff from the ERP to the loading bay.

## Validation Verdict

**VALID.** The problem is recurring (weekly across ~420 reviewed orders), directly evidenced in real exports and chat logs, and costly enough in spoiled/re-delivered cold-chain stock to justify an integrated workflow solution.

## Unchecked Assumptions and Smallest Tests

- **Unchecked assumption:** Hub 2 experiences the same morning ERP-to-Excel-to-WhatsApp cutoff race and missed-delivery pattern as Hub 1 (could not be checked because only Hub 1 logs and interviews were available). **What breaks if wrong:** Designing a dispatch workflow around Hub 1's timing that misses Hub 2's actual handoff bottlenecks.
- **Smallest pre-code test:** Shadow one full 05:30–07:00 loading shift at Hub 2 and audit the last 10 days of Hub 2 WhatsApp dispatch corrections against ERP exports; **pass signal:** Hub 2 shows the same late-edit sync gap and manual re-entry errors before truck departure.

## Methods Used

- **The Mom Test** (Rob Fitzpatrick, *The Mom Test*, 2013): used in stakeholder interviews to anchor on the last two weeks of real missed deliveries and morning workarounds rather than hypothetical feature wishes.
- **Five Whys** (Taiichi Ohno, *Toyota Production System*, 1988): traced wrong-quantity deliveries to the unlinked static snapshot between ERP and dispatch.
- **Jobs To Be Done, problem side** (Clayton M. Christensen et al., *Competing Against Luck*, 2016): framed the Dispatch Lead's job as getting every van loaded accurately before 07:00 without double-checking three disconnected tools.
- **Service Blueprint** (Nielsen Norman Group, Sarah Gibbons, 2017): mapped frontstage dispatch actions against backstage Sales Admin edits and supporting ERP/Excel/WhatsApp systems.

## Open Risks

- Direct observation of a full 05:30–07:00 loading shift at Hub 2 has not yet been recorded; current evidence comes from Hub 1 logs and interviews.
