---
stage: 2
skill: user-psychology-mapping
status: validated
created: 2026-12-08
updated: 2026-12-08
primary_user: "Warehouse Dispatch Lead (shift coordinator assigning daily truck loads)"
main_action: "Confirm and lock a validated daily dispatch manifest synced to driver manifests and ERP order status"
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

**Warehouse Dispatch Lead** at Hub 1 (chosen from the four Workflow Actors in artifact 01 because every morning order-to-truck decision passes through this role, and adoption at the dispatch desk determines whether drivers and Finance receive accurate records). [USER-FACT] Surrounding actors (Sales Admin, Drivers, Finance) are mapped via handoffs rather than separate profiles.

## Mental Model

- **Believed model:** "Once I export at 05:30 and post the list in WhatsApp, the order is final; if Sales changes anything, they will call or text me." [USER-FACT]
- **Actual model:** Sales Admins edit ERP invoices directly without notifying the warehouse, and the WhatsApp thread has no revision state, so two versions of the same order coexist silently. [FIELD-EVIDENCE]
- **Mental model gaps:** The Dispatch Lead treats the 05:30 export as an authoritative lock, whereas the ERP treats it as a mutable draft until invoicing. Any new system must make post-cutoff ERP revisions explicitly visible before truck lock.

## Motivations

Using **Fogg Behavior Model** for the target behaviour (confirming and locking a synced daily dispatch manifest):
- **Motivation:** High to avoid bay-loading chaos and driver callbacks during morning rush. [USER-FACT]
- **Ability:** Currently low in existing tools because copying, re-formatting, and cross-checking 60+ rows per morning under a 90-minute deadline is effortful and error-prone. [FIELD-EVIDENCE]
- **Prompt:** Weak — there is no automatic trigger when a late ERP edit arrives after 05:30. [FIELD-EVIDENCE]
- **Missing element:** Ability (eliminating manual re-entry) and Prompt (surfacing late ERP edits at the moment of manifest review).

## Pain Points

- Re-typing customer codes, weights, and notes from CSV to Excel every morning. [USER-FACT]
- Receiving angry calls from drivers at 08:30 when a customer's paper invoice differs from the WhatsApp load list. [USER-FACT]

## Cognitive Friction in the Real Workflow

Walking the 05:30–07:00 workflow with **Cognitive Load Theory**:
- **Step 2 (ERP -> Excel):** Dispatch Lead must mentally convert product SKUs into carton weights to estimate van capacity because the export lacks total weight per line. [HYPOTHESIS]
- **Step 3 (Excel -> WhatsApp):** Dispatch Lead holds truck assignments in working memory while scrolling back and forth between the spreadsheet and chat to verify no customer was assigned twice. [HYPOTHESIS]
- Research on operational interface usability shows that forcing users to cross-check unlinked views increases working-memory errors under time pressure. [RESEARCH] (https://www.nngroup.com/articles/minimize-cognitive-load/)

## Doubts and Trust Triggers

Using **Principles of Persuasion, for trust and doubt only**:
- **Doubt 1 ("Will the synced list actually match the latest ERP data?"):** Answered by **Authority / Transparency** — showing the exact ERP sync timestamp and highlighting any order edited after 05:30 rather than hiding sync state.
- **Doubt 2 ("What if the system locks up while trucks are waiting at the bay?"):** Answered by **Consistency / Control** — keeping a one-click CSV fallback and printable driver manifest so the Dispatch Lead is never stranded.

## Decision Triggers

- **Trigger 1:** Seeing a zero-mismatch count and clear "Synced 05:45" badge before locking a truck route. [HYPOTHESIS]
- **Trigger 2:** One-click dispatch push that sends each driver only their own stops, replacing manual copy-paste.

## Methods Used

- **Fogg Behavior Model** (B.J. Fogg, *Tiny Habits*, 2020): diagnosed that failure stems from low ability (manual re-entry) and missing prompts for late edits, not low motivation.
- **Cognitive Load Theory** (John Sweller, *Cognitive Science*, 1988): identified working-memory burdens during SKU-to-weight estimation and duplicate-assignment checks.
- **Mental Models and Conceptual Models** (Don Norman, *The Design of Everyday Things*, 2013): surfaced the mismatch between the Dispatch Lead's "export = final" belief and mutable ERP records.
- **Principles of Persuasion, for trust and doubt only** (Robert B. Cialdini, *Influence*, 2021): mapped transparency and operational control as the honest trust triggers needed for system adoption.

## Open Risks

- Hub 2 and Hub 3 Dispatch Leads have not yet been interviewed; their mental models around late ERP edits may differ from Hub 1.
