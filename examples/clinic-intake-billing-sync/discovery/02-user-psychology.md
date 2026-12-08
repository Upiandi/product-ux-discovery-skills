---
stage: 2
skill: user-psychology-mapping
status: validated
created: 2026-12-08
updated: 2026-12-08
primary_user: "Front-Desk Intake Coordinator (staff registering arriving outpatients and verifying coverage)"
main_action: "Verify and commit a unified patient check-in record synced to both the EMR visit queue and the billing/claims portal"
methods_used:
  - Fogg Behavior Model
  - Cognitive Load Theory
  - Mental Models and Conceptual Models
  - Principles of Persuasion, for trust and doubt only
evidence_counts:
  user_fact: 5
  field_evidence: 3
  research: 1
  hypothesis: 3
---
# User Psychology

## Primary User

**Front-Desk Intake Coordinator** at Branch 1 (chosen from the four Workflow Actors in artifact 01 because every patient record originates at the intake desk, and errors introduced here propagate to both doctors and billing). [USER-FACT] Patients, Doctors, and Billing Clerks are mapped via handoffs.

## Mental Model

- **Believed model:** "If I already verified the patient's card in the EMR, the clinic has the right data; billing is just opening the same visit." [USER-FACT]
- **Actual model:** The EMR and billing portal are completely separate databases; correcting a typo in the EMR later does not update the billing draft. [FIELD-EVIDENCE]
- **Mental model gaps:** Coordinators assume one clinical check-in equals one unified clinic record, whereas today it creates two independent, drift-prone records.

## Motivations

Using **Fogg Behavior Model** for the target behaviour (verifying and committing one unified check-in record):
- **Motivation:** High — coordinators want to clear the morning lobby queue quickly and avoid end-of-day calls from Billing. [USER-FACT]
- **Ability:** Low today because switching between WhatsApp, EMR, and billing tabs while reading 16-digit cards is slow and cognitively taxing. [FIELD-EVIDENCE]
- **Prompt:** Missing — nothing alerts the coordinator when a 16-digit policy number has a typo or mismatches an existing patient record. [FIELD-EVIDENCE]
- **Missing element:** Ability (single-entry bridge) and Prompt (inline validation at commit time).

## Pain Points

- Typing the same 16-digit policy ID and national ID twice while patients wait at the counter. [USER-FACT]
- Being blamed days later for a rejected claim without remembering which patient had a hurry-up check-in. [USER-FACT]

## Cognitive Friction in the Real Workflow

Walking the check-in workflow with **Cognitive Load Theory**:
- **Step 2 -> Step 3 (EMR -> Billing):** Coordinator holds 16-digit policy IDs and visit codes in working memory while switching browser tabs. [HYPOTHESIS]
- **Step 1 -> Step 2 (WhatsApp -> EMR):** Coordinator visually scans unstructured WhatsApp chat photos on a phone or secondary tab to transcribe fields. [HYPOTHESIS]
- Research on interface usability confirms that forcing users to transcribe or hold codes across unlinked screens increases transcription error rates under time pressure. [RESEARCH] (https://www.nngroup.com/articles/minimize-cognitive-load/)

## Doubts and Trust Triggers

Using **Principles of Persuasion, for trust and doubt only**:
- **Doubt 1 ("Did this check-in actually reach the doctor's EMR queue?"):** Answered by **Authority / Immediate Feedback** — displaying the live EMR queue number and timestamp immediately upon commit.
- **Doubt 2 ("What if the billing portal is down — will the patient get stuck at my desk?"):** Answered by **Control / Consistency** — guaranteeing that EMR admission succeeds independently while billing sync queues visibly for retry.

## Decision Triggers

- **Trigger 1:** Pre-filled patient record from WhatsApp lookup or returning-patient search, leaving only verification and clinic-slot selection. [HYPOTHESIS]
- **Trigger 2:** Green dual-sync receipt ("EMR Queue #14 + Billing Draft Created").

## Methods Used

- **Fogg Behavior Model** (B.J. Fogg, *Tiny Habits*, 2020): proved the bottleneck is low ability (tab-switching/re-entry) and missing validation prompts, not staff motivation.
- **Cognitive Load Theory** (John Sweller, *Cognitive Science*, 1988): pinpointed working-memory overload during 16-digit ID transcription across tabs.
- **Mental Models and Conceptual Models** (Don Norman, *The Design of Everyday Things*, 2013): surfaced the gap between the coordinator's "one clinic record" belief and two disconnected databases.
- **Principles of Persuasion, for trust and doubt only** (Robert B. Cialdini, *Influence*, 2021): grounded trust in explicit dual-system receipts and non-blocking fallback control.

## Open Risks

- Branch 2 coordinators have not been interviewed; their mental models around WhatsApp pre-registration may differ.
