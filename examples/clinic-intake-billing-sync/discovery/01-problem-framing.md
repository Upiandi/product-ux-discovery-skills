---
stage: 1
skill: problem-framing-validation
status: validated
created: 2026-12-08
updated: 2026-12-08
primary_user: "Front-Desk Intake Coordinator (staff registering arriving outpatients and verifying coverage)"
main_action: "Verify and commit a unified patient check-in record synced to both the EMR visit queue and the billing/claims portal"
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

Front-Desk Intake Coordinators at Klinik Sehat Bersama spend 4–7 minutes per arriving patient re-typing demographics and 16-digit insurance/BPJS numbers from WhatsApp pre-registrations or paper forms into the EMR and then again into a separate billing portal, causing morning check-in queues and 24 monthly claim rejections from transcription typos. [USER-FACT] [FIELD-EVIDENCE]

## Business Context

Klinik Sehat Bersama runs two outpatient branches serving ~140 visits per day across general practice, dental, and pediatrics. [USER-FACT] Delayed or rejected insurance/BPJS claims tie up working capital for 30–60 days, and morning lobby congestion is the top complaint recorded at Branch 1. [USER-FACT]

## Who Experiences It

- **Front-Desk Intake Coordinator (Primary User):** greets arriving patients, verifies identity/insurance cards, creates the EMR visit entry, and opens the billing draft. [USER-FACT]
- **Patient:** sends pre-registration details via WhatsApp or fills a paper slip at the desk. [FIELD-EVIDENCE]
- **Doctor / Nurse:** consumes the EMR visit queue once check-in completes. [USER-FACT]
- **Billing Clerk:** submits end-of-day claims from the billing portal and handles insurer rejections. [USER-FACT]

## Frequency and Severity

In last month's Branch 1 claim-rejection log, 24 of 310 submitted insurance/BPJS claims (7.7%) were bounced or delayed due to mismatched policy digits, birthdates, or visit-type codes between the EMR and the billing portal. [FIELD-EVIDENCE] Billing Clerks estimate each rejected claim takes 25–40 minutes to trace and resubmit. [HYPOTHESIS]

## Current Alternatives and Their Costs

- **Manual Triple Entry (WhatsApp/Paper -> EMR -> Billing Portal):** no extra software cost, but slow during 08:00–10:30 peak arrivals and error-prone on 16-digit IDs. [FIELD-EVIDENCE]
- **End-of-Day Spreadsheet Reconciliation:** catches some mismatches before submission, but only after the patient has left and the billing clerk must call the front desk. [FIELD-EVIDENCE]

## Real Workflow Map

Using **Service Blueprint** across frontstage, backstage, and supporting systems:

1. **Patient pre-registers or arrives (Frontstage -> WhatsApp / Paper):** Patient sends photo/text of ID and insurance card via WhatsApp or writes on a paper slip.
2. **Coordinator enters EMR (Frontstage -> EMR System):** Coordinator types patient details into the EMR to place the patient in the doctor's queue.
3. **Coordinator re-enters Billing Portal (Backstage / Billing System):** Coordinator switches browser tabs and re-types the same patient details and policy number into the billing portal to open a visit draft.
4. **Billing Clerk submits claims (Backstage -> Insurer Portal):** At day end, Billing Clerk submits drafts; typos made in Step 3 surface weeks later as rejections. [FIELD-EVIDENCE]

**Five Whys on claim rejections:**
1. Why were 24 claims rejected last month? Because policy numbers and birthdates in the billing portal did not match the insurer's records or the EMR.
2. Why did the billing portal have different digits from the EMR? Because the coordinator typed them separately into two unlinked systems.
3. Why were typos not caught at the desk? Because the billing portal had no format/checksum check and was filled hurriedly while the lobby queue grew.
4. Why was data entered twice? Because the EMR and billing portal share no check-in API or bridge.
5. **Root cause:** Patient check-in data is re-keyed manually across two disconnected systems under lobby queue pressure with no inline validation.

## Validation Verdict

**VALID.** The problem is daily (140 visits/day), directly evidenced in last month's 24 rejected claims and lobby bottlenecks, and rooted in a clear manual-bridge gap.

## Unchecked Assumptions and Smallest Tests

- **Unchecked assumption:** Branch 2 outpatient intake suffers from the same hurried dual-entry claim rejections as Branch 1 (could not be checked because only Branch 1 logs and staff interviews were collected). **What breaks if wrong:** Rolling out an intake sync flow tailored to Branch 1's queue that fails to address Branch 2's actual rejection causes.
- **Smallest pre-code test:** Observe one morning rush (07:30–10:00) at Branch 2 front desk and cross-check the last 15 rejected claims against EMR check-in timestamps; **pass signal:** at least half of Branch 2 rejections trace back to manual re-entry mismatches during peak intake.

## Methods Used

- **The Mom Test** (Rob Fitzpatrick, *The Mom Test*, 2013): interviewed Branch 1 coordinators and the billing clerk about last month's actual rejected claims and morning rush rather than feature wishlists.
- **Five Whys** (Taiichi Ohno, *Toyota Production System*, 1988): traced claim rejections to hurried dual-entry across unlinked EMR and billing systems.
- **Jobs To Be Done, problem side** (Clayton M. Christensen et al., *Competing Against Luck*, 2016): framed the coordinator's job as admitting an arriving patient accurately in one pass without holding up the lobby.
- **Service Blueprint** (Nielsen Norman Group, Sarah Gibbons, 2017): mapped frontstage check-in against backstage EMR, billing, and insurer-claim handoffs.

## Open Risks

- Branch 2 intake workflow has not been directly observed yet; evidence comes from Branch 1 logs and interviews.
