---
stage: 3
skill: business-ux-strategy
status: validated
created: 2026-12-08
updated: 2026-12-08
primary_user: "Warehouse Dispatch Lead (shift coordinator assigning daily truck loads)"
main_action: "Confirm and lock a validated daily dispatch manifest synced to driver manifests and ERP order status"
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

Reduce cold-chain missed, duplicated, and wrong-quantity deliveries from ~2.1% (9 per 420 orders) to under 0.5% within 60 days of rollout, while cutting morning dispatch preparation time from 60–90 minutes to under 20 minutes per shift. [USER-FACT]

## Value Proposition Options and the Chosen One

Using **Positioning** (alternatives: ERP CSV + Excel + WhatsApp; full-suite TMS software) and **Value Proposition Canvas**:

- **Option A — Automated ERP-to-WhatsApp Text Broadcaster:** Automatically formats ERP exports into WhatsApp messages with no dispatch review screen. *Trade-off:* fast to build, but fails to catch late ERP edits or duplicate truck assignments before trucks load.
- **Option B — Verified Sync with Exception Guardrails (CHOSEN by operations manager, 2026-12-08):** Pulls live ERP orders into one manifest workspace, flags post-cutoff edits and truck weight warnings visibly, and lets the Dispatch Lead lock truck loads once to push driver manifests and update ERP status. [USER-FACT] *Trade-off:* requires the Dispatch Lead to use one lightweight web workspace during the 05:30–07:00 window instead of staying purely inside Excel.
- **Option C — Full Route-Optimisation TMS:** Replaces dispatchers' route judgement with automated GPS routing and dynamic scheduling. *Trade-off:* high implementation cost and high switching resistance from experienced Dispatch Leads.

**Canvas Fit for Option B:** Directly relieves the two highest-load pains from artifact 02 — manual CSV/WhatsApp re-entry and silent post-05:30 ERP edits — while matching the Dispatch Lead's need for explicit control before lock. [FIELD-EVIDENCE]

## Differentiation

- **Against ERP CSV + Excel + WhatsApp:** Eliminates static snapshot drift and manual copy-paste by maintaining a live revision link to the ERP and generating per-driver manifests from one locked record. [FIELD-EVIDENCE]
- **Against Full-Suite Enterprise TMS:** Focuses strictly on the 05:30–07:00 manifest-lock and ERP sync gap, avoiding months of route-solver configuration and preserving the Dispatch Lead's local route knowledge. [USER-FACT]

## Offer and Main Action

- **Offer:** An integrated dispatch-sync workspace connecting the accounting ERP, the Warehouse Dispatch Lead's manifest desk, and driver delivery notifications.
- **Main Action:** Confirm and lock a validated daily dispatch manifest synced to driver manifests and ERP order status. [USER-FACT]

## Anti-Scope

- No live GPS truck tracking map or driver telemetry in this build.
- No automated route-optimisation solver (Dispatch Leads assign routes manually using local knowledge).
- No customer-facing order tracking portal.
- No editing of ERP prices, taxes, or customer master records inside the dispatch workspace (ERP remains the financial system of record).

## Hypothesis Risks

Using **The Four Product Risks, strategy check**:
- **Value:** Low risk — Dispatch Leads actively want to stop morning re-typing and driver callbacks. [USER-FACT]
- **Usability:** Medium risk — if the workspace requires more clicks than sorting Excel, users will revert to spreadsheets during the 06:30 rush. [HYPOTHESIS]
- **Feasibility:** Medium risk — depends on reliable read/write access to the accounting ERP's order API or scheduled export, mitigated by keeping a fast CSV fallback. [HYPOTHESIS]
- **Viability:** Low risk — avoids expensive per-seat enterprise TMS licensing while protecting cold-chain margin. [HYPOTHESIS]

## Methods Used

- **Positioning** (April Dunford, *Obviously Awesome*, 2019): anchored differentiation against the real alternatives (Excel + WhatsApp and full-suite TMS).
- **Value Proposition Canvas** (Alexander Osterwalder et al., *Value Proposition Design*, 2014): verified that Option B relieves the exact cognitive and operational pains from artifact 02.
- **The Four Product Risks, strategy check** (Marty Cagan, *Inspired*, 2017): surfaced usability-under-rush and ERP integration feasibility as the two risks requiring explicit guardrails in Stage 4.
