---
stage: 4
skill: psych-driven-journey-ia
status: validated
created: 2026-12-08
updated: 2026-12-08
primary_user: "Front-Desk Intake Coordinator (staff registering arriving outpatients and verifying coverage)"
main_action: "Verify and commit a unified patient check-in record synced to both the EMR visit queue and the billing/claims portal"
methods_used:
  - Journey Mapping
  - Information Architecture
  - Hick's Law
  - Service Blueprint
evidence_counts:
  user_fact: 4
  field_evidence: 4
  research: 0
  hypothesis: 2
---
# Journey and Information Architecture

## Primary Journey

| Step | User action | Doubt reduced | Proof used | Content needed |
| --- | --- | --- | --- | --- |
| 1 | Searches arriving patient by name, national ID, or WhatsApp pre-reg code | "Do I have to type this patient from scratch again?" | Returning-patient and WhatsApp pre-registration records appear immediately with last-visit coverage pre-filled [USER-FACT] | Search bar, pre-reg match card |
| 2 | Verifies demographics and 16-digit policy/BPJS number | "Did I misread or mistype a digit on the card?" | Inline format/checksum validator highlights invalid length or mismatched birthdate before commit [FIELD-EVIDENCE] | Patient form with inline validation badges |
| 3 | Selects clinic unit and doctor queue slot | "Is this doctor's session actually open right now?" | Live clinic slot availability pulled from the EMR schedule [FIELD-EVIDENCE] | Clinic/doctor selector grouped by specialty |
| 4 | Reviews unified summary and commits check-in | "Am I creating a duplicate visit or sending wrong data?" | Duplicate-visit warning if same patient is already queued today, plus clear EMR + Billing target summary [HYPOTHESIS] | Unified commit summary, primary Commit Check-In button |
| 5 | Sees dual-system sync receipt (EMR Queue # + Billing Draft ID) | "Did both the doctor's EMR and billing actually get this?" | Immediate EMR queue number and Billing draft reference shown side by side on screen [FIELD-EVIDENCE] | Dual-sync receipt banner |
| 6 | Resolves or monitors any queued billing sync in Sync Exceptions | "If billing was slow, did it get lost?" | Sync Exceptions tab lists queued/failed billing writes with one-click retry while EMR queue remains unaffected [HYPOTHESIS] | Sync Exceptions list, Retry button |

## Information Architecture

- **Organisation:** Two focused operational views matching the coordinator's workflow: **Check-In Desk** (lookup, inline verification, commit) and **Sync Exceptions** (queued or failed billing syncs awaiting retry). [USER-FACT]
- **Labelling:** Uses clinic desk language ("Patient Lookup", "Policy Number", "EMR Queue #", "Billing Draft") rather than technical terms ("webhook", "idempotency key", "payload"). [FIELD-EVIDENCE]
- **Navigation:** Two-tab header with a live badge showing pending Sync Exceptions count; **Hick's Law** applied in Step 3 by grouping doctors under three clinic units (General, Dental, Pediatrics) instead of one long list. [USER-FACT]
- **Search:** Instant single-field search accepting name, phone, national ID, or WhatsApp pre-reg code. [USER-FACT]
- **Service Blueprint Handoffs:** Step 4 commit calls the EMR check-in API synchronously (must succeed or show immediate error) and dispatches the Billing draft API asynchronously with automatic retry queueing in Sync Exceptions.

## Edge Cases

### Incomplete Input or Interrupted Workflow

If a patient steps away to find their insurance card mid-check-in, the coordinator can park the draft check-in locally without committing to the EMR or Billing, and serve the next patient in line immediately. What the design must provide: a "Park Draft" action and a parked-drafts strip at the top of Check-In Desk.

### Cost, Effort, or Switching Resistance

During the 08:30 rush, coordinators will resist if they must click through multiple screens. What the design must provide: single-screen check-in layout with keyboard-tab flow and pre-filled returning-patient fields so check-in is faster than opening the EMR directly.

### Trust or Data Accuracy Doubt

If a coordinator suspects a returning patient's insurance status changed since last visit, the verification step shows the "Last Verified Date" beside the policy number and allows one-click inline editing before commit.

### Repeat User and Integration Failure Recovery

If the Billing/Claims API is down or times out during check-in, the EMR queue admission still completes immediately so the patient sees the doctor without delay, and the billing payload is saved in Sync Exceptions with a visible "Queued for Billing Sync" badge and one-click manual retry.

## Content Requirements

| Page or section | Journey step | Job | Proof it must carry | Provided by |
| --- | --- | --- | --- | --- |
| Check-In Desk | 1–5 | Admit patient accurately in one pass | Pre-reg/EMR match, inline policy checksum, live EMR queue # | WhatsApp pre-reg + EMR API |
| Sync Exceptions | 6 | Ensure no billing draft is lost on API failure | Failed/queued visit list, error reason, one-click retry | Integration retry queue |

## Methods Used

- **Journey Mapping** (Nielsen Norman Group, 2016): mapped all six check-in steps with explicit doubt/friction and system proof per step.
- **Information Architecture** (Morville and Rosenfeld, 2015): organised views around Check-In Desk and Sync Exceptions using clinic desk vocabulary.
- **Hick's Law** (Hick, 1952): grouped doctor queues by clinic unit to speed up slot selection during peak hours.
- **Service Blueprint** (Nielsen Norman Group, 2017): decoupled synchronous EMR queue admission from asynchronous Billing draft creation.

## Open Risks

- Duplicate-visit warning effectiveness and Sync Exceptions retry usability remain untested until a Branch 1 pilot.
- Branch 2 coordinators were not interviewed; clinic-unit grouping should be confirmed at Branch 2 before rollout there.
