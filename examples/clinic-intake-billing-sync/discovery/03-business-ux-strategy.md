---
stage: 3
skill: business-ux-strategy
status: validated
created: 2026-12-08
updated: 2026-12-08
primary_user: "Front-Desk Intake Coordinator (staff registering arriving outpatients and verifying coverage)"
main_action: "Verify and commit a unified patient check-in record synced to both the EMR visit queue and the billing/claims portal"
methods_used:
  - Positioning
  - Value Proposition Canvas
  - The Four Product Risks, strategy check
evidence_counts:
  user_fact: 5
  field_evidence: 2
  research: 0
  hypothesis: 3
---
# Business and UX Strategy

## Business Goal and Success Metric

Reduce billing/claims rejections caused by intake transcription errors from 7.7% (24 per 310 claims) to under 1.5% within 60 days, and cut average check-in time per patient from 4–7 minutes to under 90 seconds. [USER-FACT]

## Value Proposition Options and the Chosen One

Using **Positioning** (alternatives: manual triple entry; replacing the entire clinic EMR + billing suite) and **Value Proposition Canvas**:

- **Option A — Nightly Batch Sync Script (EMR -> Billing):** Runs an overnight script copying EMR visits into the billing portal. *Trade-off:* requires zero front-desk UI change, but cannot catch policy-number typos at the desk while the patient is still present.
- **Option B — Single-Entry Check-In Bridge (CHOSEN by clinic director, 2026-12-08):** One lightweight check-in screen that pulls WhatsApp pre-registrations or returning-patient records, validates ID/policy format inline, and commits once to both the EMR queue and Billing draft. [USER-FACT] *Trade-off:* requires front-desk staff to check in via the bridge screen instead of typing directly into the EMR.
- **Option C — Full Clinic ERP/EMR Replacement:** Replaces both existing EMR and billing systems with a single monolithic platform. *Trade-off:* disruptive migration, doctor retraining, and high cost.

**Canvas Fit for Option B:** Eliminates dual data entry and catches 16-digit typos while the patient is at the counter, directly addressing the two top pains from artifact 02. [FIELD-EVIDENCE]

## Differentiation

- **Against Manual Triple Entry:** Replaces two separate manual transcriptions with one validated commit and immediate dual-system confirmation. [FIELD-EVIDENCE]
- **Against Full EMR Replacement:** Preserves doctors' existing EMR and Billing Clerks' existing claims portal while bridging the exact intake gap between them. [USER-FACT]

## Offer and Main Action

- **Offer:** A unified front-desk check-in bridge connecting pre-registration lookup, the outpatient EMR, and the billing/claims portal.
- **Main Action:** Verify and commit a unified patient check-in record synced to both the EMR visit queue and the billing/claims portal. [USER-FACT]

## Anti-Scope

- No clinical charting, diagnosis entry, or e-prescription features (remains in the EMR).
- No automated final claim submission to insurers without Billing Clerk review.
- No patient-facing native mobile app.
- No overhaul of doctor appointment scheduling rules in this build.

## Hypothesis Risks

Using **The Four Product Risks, strategy check**:
- **Value:** Low risk — both front-desk coordinators and billing staff directly feel the pain of dual entry and rejected claims. [USER-FACT]
- **Usability:** Medium risk — if the bridge screen takes more steps than the EMR's quick-add form, coordinators will bypass it during the 08:30 rush. [HYPOTHESIS]
- **Feasibility:** Medium risk — depends on EMR and Billing API stability; mitigated by decoupling EMR queue admission from Billing retry queueing. [HYPOTHESIS]
- **Viability:** Low risk — avoids costly full-EMR replacement while recovering delayed claim revenue. [HYPOTHESIS]

## Methods Used

- **Positioning** (April Dunford, *Obviously Awesome*, 2019): positioned Option B against manual triple entry and full EMR replacement.
- **Value Proposition Canvas** (Alexander Osterwalder et al., *Value Proposition Design*, 2014): confirmed Option B relieves dual-entry load and typo anxiety.
- **The Four Product Risks, strategy check** (Marty Cagan, *Inspired*, 2017): flagged rush-hour usability and decoupled API resilience as mandatory constraints for Stage 4.
