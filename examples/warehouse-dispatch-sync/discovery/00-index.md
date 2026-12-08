---
stage: index
skill: product-ux-discovery
status: validated
created: 2026-12-08
updated: 2026-12-08
primary_user: "Warehouse Dispatch Lead (shift coordinator assigning daily truck loads)"
main_action: "Confirm and lock a validated daily dispatch manifest synced to driver manifests and ERP order status"
methods_used: []
evidence_counts:
  user_fact: 3
  field_evidence: 3
  research: 0
  hypothesis: 2
---
# Discovery Dossier Index

## Project Snapshot

- Business: Nusantara Cold-Chain Distribution, a regional frozen-food distributor running 14 refrigerated vans across 3 hubs. [USER-FACT]
- Problem in one sentence: daily sales orders exported from the accounting ERP are manually re-typed into a dispatch spreadsheet and pasted into driver WhatsApp groups, causing missed or duplicated deliveries and stock mismatches. [FIELD-EVIDENCE]
- Primary User: Warehouse Dispatch Lead (shift coordinator assigning daily truck loads)
- Main Action: Confirm and lock a validated daily dispatch manifest synced to driver manifests and ERP order status
- Current stage: Complete. Gate verdict PASS WITH RISKS, 2026-12-08.

## Stage Status

| Stage | Artifact | Status | Gate or verdict |
| --- | --- | --- | --- |
| 1. Problem Framing | 01-problem-framing.md | validated | Problem verdict VALID |
| 2. User Psychology | 02-user-psychology.md | validated | Complete |
| 3. Business and UX Strategy | 03-business-ux-strategy.md | validated | Option B chosen by operations manager, 2026-12-08 |
| 4. Journey and Information Architecture | 04-journey-ia.md | validated | No GAP steps |
| 5. Pre-Build UX Gate | 05-ux-gate-report.md | validated | PASS WITH RISKS |

## Key Findings

### Problem

Nine of roughly 420 weekly deliveries in the reviewed two-week log were missed, duplicated, or sent with wrong quantities because the ERP export, the dispatch spreadsheet, and the driver WhatsApp group operate as three disconnected records maintained by manual copy-paste. [FIELD-EVIDENCE]

### User Psychology

The Warehouse Dispatch Lead's resistance to previous software trials stems from ability and trust barriers, not lack of motivation: during the 05:30–07:00 loading rush, any tool requiring extra clicks or showing stale ERP quantities forces a fallback to the shared Excel sheet and WhatsApp voice notes. [USER-FACT] Their mental model assumes "if it is in the WhatsApp group, the driver has the latest revision", which collides with edited ERP invoices arriving after 06:00. [HYPOTHESIS]

### Strategy

The chosen strategy is **Verified Sync with Exception Guardrails**: pull confirmed ERP orders automatically into one dispatch manifest, highlight post-cutoff edits visibly, and let the Dispatch Lead lock truck assignments in one pass with automated driver manifest push. [USER-FACT]

### Journey and Information Architecture

Six steps from morning ERP sync check to locked truck manifest and driver acknowledgement, structured around three operational views (Today's Queue, Truck Loads, Exceptions & Sync Log) mapped via Service Blueprint to ERP and driver messaging handoffs. [FIELD-EVIDENCE]

## Gate Verdict

PASS WITH RISKS, 2026-12-08, recorded in `05-ux-gate-report.md`. No blocking issues. No override was needed or requested.

## Open Risks

- Whether drivers will reliably tap an acknowledgement link instead of replying "ready" in WhatsApp remains a hypothesis until a two-week pilot. [HYPOTHESIS]
- ERP API rate limits or morning export delays could stall the 05:30 queue if the fallback CSV import path is not kept fast.

## Build Handoff Brief

**What is being built:** an integrated dispatch-sync workspace for Nusantara Cold-Chain Distribution that ingests confirmed sales orders from the accounting ERP, lets the Warehouse Dispatch Lead assign and lock daily truck manifests, and pushes structured per-driver manifests while writing dispatch status back to the ERP.

**For whom:** the Warehouse Dispatch Lead, one Primary User. Sales Admins (ERP order entry), Drivers (manifest recipients), and Finance (reconciliation) are surrounding actors connected via system handoffs, not primary journey users in this build.

**The main action:** confirm and lock a validated daily dispatch manifest synced to driver manifests and ERP order status, completable during the 05:30–07:00 dispatch window.

**The journey in short:** review auto-synced ERP orders, inspect flagged post-cutoff changes, assign orders to truck routes, resolve weight/capacity warnings, lock the manifest (pushing driver manifests and updating ERP status), and monitor driver acknowledgements. Full specification in `04-journey-ia.md`.

**Content and proof each step needs:** live ERP order timestamps and revision badges, truck capacity limits maintained by operations, and explicit sync-status receipts per driver dispatch.

**Existing systems and integration points:** Accounting ERP (inbound sales orders + outbound dispatch status write-back), Driver WhatsApp/messaging webhook (outbound per-driver manifest link), and CSV fallback uploader for ERP downtime.

**Manual re-entry eliminated:** eliminates re-typing ERP order lines into the shared dispatch Excel sheet and manually copying/pasting per-driver load lists into WhatsApp chat threads.

**Operational and failure constraints:** if the ERP sync or messaging webhook fails during the 05:30–07:00 dispatch window, the system must allow immediate CSV upload and printable/copyable per-driver manifest fallback without blocking truck departure, queueing ERP status write-back for retry.

**Anti-scope, binding on the build:** no GPS live-tracking map, no automated route optimisation solver, no customer-facing delivery portal, and no ERP invoice editing inside this workspace. Full list in `03-business-ux-strategy.md`.

**Open risks the builder must not silently resolve:** post-cutoff ERP edits must never silently overwrite a locked truck load without an explicit Dispatch Lead review prompt; the CSV fallback path must remain first-class alongside the API sync.
