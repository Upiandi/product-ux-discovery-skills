# Golden Example: Nusantara Cold-Chain Dispatch Sync

This example is a complete Discovery Dossier produced by running all five stages of the pipeline for an **integrated software and system** project supporting a Forward Deployed Engineer.

The business, Nusantara Cold-Chain Distribution, is fictional, and so are its people, hubs, and numbers. It was written as a realistic scenario for a regional distributor whose warehouse dispatchers manually re-key daily sales orders from an accounting ERP CSV export into a tracking spreadsheet and driver WhatsApp groups, causing missed and duplicated deliveries. Inside the dossier, the evidence labels show how each claim is sourced in a real engagement: statements from interviews are `[USER-FACT]`, material from dispatch logs and WhatsApp threads is `[FIELD-EVIDENCE]`, external UX findings carry `[RESEARCH]` with a source URL, and unverified assumptions remain `[HYPOTHESIS]`.

## What this example demonstrates

- **Internal operational & multi-system integration:** connects an Accounting ERP, a dispatch manifest workspace, and driver messaging without building a bloated TMS.
- **Depth over breadth:** anchors Stage 2 psychology deeply on **one Primary User** (the Warehouse Dispatch Lead) while mapping surrounding actors (Sales Admin, Drivers, Finance) and systems via **Service Blueprint**.
- **FDE Build Handoff Brief:** `00-index.md` specifies **Existing systems and integration points**, **Manual re-entry eliminated**, and **Operational and failure constraints** (including a first-class CSV fallback when the ERP API stalls).

## Read the dossier in order

1. [`discovery/01-problem-framing.md`](discovery/01-problem-framing.md) — Mom Test, Five Whys, JTBD, and Service Blueprint (`VALID`)
2. [`discovery/02-user-psychology.md`](discovery/02-user-psychology.md) — Fogg Behavior Model, Cognitive Load, Mental Models, and Trust Triggers
3. [`discovery/03-business-ux-strategy.md`](discovery/03-business-ux-strategy.md) — 3 options, human-chosen Option B, Anti-Scope, and Four Product Risks
4. [`discovery/04-journey-ia.md`](discovery/04-journey-ia.md) — 6-step primary journey, Service Blueprint handoffs, IA, and 4 system edge cases
5. [`discovery/05-ux-gate-report.md`](discovery/05-ux-gate-report.md) — Heuristic Evaluation, Cognitive Walkthrough, and `PASS WITH RISKS` verdict
6. [`discovery/00-index.md`](discovery/00-index.md) — Executive summary and FDE Build Handoff Brief

The dossier passes the repository validator with zero errors and zero warnings:

```bash
python3 scripts/validate_artifacts.py examples/warehouse-dispatch-sync/discovery
```
