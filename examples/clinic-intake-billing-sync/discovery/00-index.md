---
stage: index
skill: product-ux-discovery
status: validated
created: 2026-12-08
updated: 2026-12-08
primary_user: "Front-Desk Intake Coordinator (staff registering arriving outpatients and verifying coverage)"
main_action: "Verify and commit a unified patient check-in record synced to both the EMR visit queue and the billing/claims portal"
methods_used: []
evidence_counts:
  user_fact: 3
  field_evidence: 3
  research: 0
  hypothesis: 2
---
# Discovery Dossier Index

## Project Snapshot

- Business: Klinik Sehat Bersama, a two-branch outpatient clinic handling ~140 patient visits per day. [USER-FACT]
- Problem in one sentence: front-desk intake coordinators manually re-type patient demographics and insurance/BPJS numbers across WhatsApp/paper forms, the EMR, and the billing portal, causing 8–12 minute check-in delays and monthly claim rejections from typos. [FIELD-EVIDENCE]
- Primary User: Front-Desk Intake Coordinator (staff registering arriving outpatients and verifying coverage)
- Main Action: Verify and commit a unified patient check-in record synced to both the EMR visit queue and the billing/claims portal
- Current stage: Complete. Gate verdict PASS WITH RISKS, 2026-12-08.

## Stage Status

| Stage | Artifact | Status | Gate or verdict |
| --- | --- | --- | --- |
| 1. Problem Framing | 01-problem-framing.md | validated | Problem verdict VALID |
| 2. User Psychology | 02-user-psychology.md | validated | Complete |
| 3. Business and UX Strategy | 03-business-ux-strategy.md | validated | Option B chosen by clinic director, 2026-12-08 |
| 4. Journey and Information Architecture | 04-journey-ia.md | validated | No GAP steps |
| 5. Pre-Build UX Gate | 05-ux-gate-report.md | validated | PASS WITH RISKS |

## Key Findings

### Problem

Of 310 insurance/BPJS claims reviewed last month, 24 were rejected or delayed on first submission due to mismatched policy numbers, birthdates, or visit codes re-keyed between the EMR and the billing portal. [FIELD-EVIDENCE]

### User Psychology

Intake coordinators do not lack care; during the 08:00–10:30 morning rush, switching between three unlinked windows forces them to hold 16-digit policy IDs in working memory, causing silent copy-paste slips. [USER-FACT] Their mental model assumes "once verified in the EMR, billing has the same verified patient data", which fails because the two systems share no sync bridge. [HYPOTHESIS]

### Strategy

The chosen strategy is **Single-Entry Check-In Bridge**: capture or pull pre-registration once, run an inline format/eligibility check at the desk, and commit one verified check-in record that writes to both the EMR queue and the billing draft. [USER-FACT]

### Journey and Information Architecture

Six steps from patient arrival lookup to dual-system commit confirmation, structured in two operational views (Check-In Desk and Sync Exceptions) with Service Blueprint handoffs to EMR and Billing. [FIELD-EVIDENCE]

## Gate Verdict

PASS WITH RISKS, 2026-12-08, recorded in `05-ux-gate-report.md`. No blocking issues. No override was needed or requested.

## Open Risks

- Branch 2 coordinators have not yet been interviewed; their morning queue patterns are assumed similar to Branch 1. [HYPOTHESIS]
- External insurer eligibility API latency during peak hours could slow check-in if asynchronous retry is not decoupled from EMR queue admission.

## Build Handoff Brief

**What is being built:** an integrated patient intake and check-in bridge for Klinik Sehat Bersama that lets the Front-Desk Intake Coordinator verify patient identity and coverage once and commit the record simultaneously to the EMR visit queue and the billing/claims portal.

**For whom:** the Front-Desk Intake Coordinator, one Primary User. Patients (pre-registration senders), Doctors/Nurses (EMR queue consumers), and Billing Clerks (claim submitters) are surrounding actors connected via system handoffs.

**The main action:** verify and commit a unified patient check-in record synced to both the EMR visit queue and the billing/claims portal, completable in under 90 seconds per arriving patient.

**The journey in short:** look up pre-registration or walk-in patient, validate ID/policy format inline, confirm doctor/clinic slot, commit unified check-in, verify dual-system sync receipt (EMR + Billing), and handle any sync retry in Exceptions. Full specification in `04-journey-ia.md`.

**Content and proof each step needs:** inline policy-number checksum/format feedback, real-time EMR queue confirmation ID, and explicit Billing draft ID or queued-retry badge.

**Existing systems and integration points:** Outpatient EMR (outbound patient check-in + visit queue creation), Billing/Claims Portal (outbound verified patient + coverage draft), and WhatsApp pre-registration form (inbound lookup).

**Manual re-entry eliminated:** eliminates re-typing patient name, national ID, birthdate, and 16-digit insurance/BPJS numbers from WhatsApp/paper into the EMR and then a second time into the billing portal.

**Operational and failure constraints:** if the Billing/Claims API or external eligibility check is slow or offline, the patient must still be admitted to the EMR doctor queue immediately without blocking care, while the billing sync is queued with a visible retry badge.

**Anti-scope, binding on the build:** no full EMR clinical charting, no automated final claim submission to insurers without Billing Clerk review, no patient mobile app, and no appointment-scheduling overhaul in this build. Full list in `03-business-ux-strategy.md`.

**Open risks the builder must not silently resolve:** billing sync failures must never block EMR queue admission; any duplicate national ID or policy mismatch must prompt explicit coordinator confirmation rather than silently overwriting existing records.
