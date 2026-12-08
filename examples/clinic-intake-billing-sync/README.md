# Golden Example: Klinik Sehat Bersama Intake & Billing Sync

This example is a complete Discovery Dossier produced by running all five stages of the pipeline for a **multi-system healthcare operations** project supporting a Forward Deployed Engineer.

The clinic network, Klinik Sehat Bersama, is fictional, and so are its staff, patients, and numbers. It was written as a realistic scenario for a two-branch outpatient clinic where front-desk intake coordinators manually re-key patient registration and insurance/BPJS eligibility details from paper forms and WhatsApp pre-registrations into both the Electronic Medical Record (EMR) and a separate billing/claims portal, causing check-in bottlenecks and rejected claims. Inside the dossier, the evidence labels show how each claim is sourced in a real engagement: interview statements are `[USER-FACT]`, reviewed intake logs and rejection sheets are `[FIELD-EVIDENCE]`, external UX findings carry `[RESEARCH]` with a source URL, and unverified assumptions remain `[HYPOTHESIS]`.

## What this example demonstrates

- **Cross-system intake-to-billing synchronization:** eliminates triple data entry across WhatsApp/paper, EMR, and the billing/claims portal while keeping clinical and financial systems decoupled.
- **High-accuracy, error-prevention psychology:** anchors Stage 2 on **one Primary User** (the Front-Desk Intake Coordinator) under queue pressure, using Cognitive Load Theory and Fogg Behavior Model.
- **Honest gate outcome:** ends in `PASS WITH RISKS` with explicit operational/failure constraints (offline/API-timeout fallback so patient care is never blocked).

## Read the dossier in order

1. [`discovery/01-problem-framing.md`](discovery/01-problem-framing.md) — Mom Test, Five Whys, JTBD, and Service Blueprint (`VALID`)
2. [`discovery/02-user-psychology.md`](discovery/02-user-psychology.md) — Fogg Behavior Model, Cognitive Load, Mental Models, and Trust Triggers
3. [`discovery/03-business-ux-strategy.md`](discovery/03-business-ux-strategy.md) — 3 options, human-chosen Option B, Anti-Scope, and Four Product Risks
4. [`discovery/04-journey-ia.md`](discovery/04-journey-ia.md) — 6-step check-in & sync journey, IA, and 4 mandatory system edge cases
5. [`discovery/05-ux-gate-report.md`](discovery/05-ux-gate-report.md) — Heuristic Evaluation, Cognitive Walkthrough, and `PASS WITH RISKS` verdict
6. [`discovery/00-index.md`](discovery/00-index.md) — Executive summary and FDE Build Handoff Brief

The dossier passes the repository validator with zero errors and zero warnings:

```bash
python3 scripts/validate_artifacts.py examples/clinic-intake-billing-sync/discovery
```
