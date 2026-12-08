---
stage: index
skill: product-ux-discovery
status: validated
created: 2026-12-06
updated: 2026-12-06
primary_user: "Cafe buyer (owner or purchasing staff of a small cafe)"
main_action: "Submit a wholesale bean reorder"
methods_used: []
evidence_counts:
  user_fact: 4
  field_evidence: 4
  research: 0
  hypothesis: 3
---
# Discovery Dossier Index

## Project Snapshot

- Business: Kopi Kala Roastery, a small roastery selling wholesale beans to 23 small cafes. [USER-FACT]
- Problem in one sentence: wholesale orders placed inside WhatsApp chats are buried, recapped by hand, and shipped wrong or not at all. [FIELD-EVIDENCE]
- Primary User: Cafe buyer (owner or purchasing staff of a small cafe)
- Main Action: Submit a wholesale bean reorder
- Current stage: Complete. Gate verdict PASS WITH RISKS, 2026-12-06.

## Stage Status

| Stage | Artifact | Status | Gate or verdict |
| --- | --- | --- | --- |
| 1. Problem Framing | 01-problem-framing.md | validated | Problem verdict VALID |
| 2. User Psychology | 02-user-psychology.md | validated | Complete |
| 3. Business and UX Strategy | 03-business-ux-strategy.md | validated | Option A chosen by owner, 2026-12-06 |
| 4. Journey and Information Architecture | 04-journey-ia.md | validated | No GAP steps |
| 5. Pre-Build UX Gate | 05-ux-gate-report.md | validated | PASS WITH RISKS |

## Key Findings

### Problem

Six of about 35 wholesale orders in the reviewed month went wrong, and the root cause is structural: a chat stream is being used as the order of record, maintained by a part-time evening recap. [FIELD-EVIDENCE]

### User Psychology

The buyer's ordering behaviour fails on ability and prompt, not motivation: ordering is effortful, unconfirmed, and triggered only when the bag is nearly empty. [FIELD-EVIDENCE] The buyer's conversational mental model, "I told them, so they know", collides with a recap-based reality they cannot see. [HYPOTHESIS]

### Strategy

The chosen value proposition is reliability first: the usual order, recorded the moment it is sent, with stock and roast date visible. [USER-FACT] Freshness supports the offer as proof, through the roast date, rather than leading it.

### Journey and Information Architecture

Seven steps from the partner ordering page to a paid order matched by one reference, organised in three areas (Order, My Orders, Prices and Roast Days), with grouping by the bean's role in the cafe. [FIELD-EVIDENCE]

## Gate Verdict

PASS WITH RISKS, 2026-12-06, recorded in `05-ux-gate-report.md`. No blocking issues. No override was needed or requested.

## Open Risks

- The buyer's belief that silence means confirmation is a hypothesis, mitigated by design through an explicit confirmation at submission. [HYPOTHESIS]
- Catalogue grouping by cafe role has not been validated by card sorting. [HYPOTHESIS]
- Stock accuracy depends on the admin updating after each roast day; this is an operational risk the owner accepted knowingly. [USER-FACT]
- Named-cafe social proof is unavailable until the owner collects permission, and no part of the design depends on it. [USER-FACT]

## Build Handoff Brief

**What is being built:** a partner-only wholesale ordering system for Kopi Kala Roastery, where existing cafe partners reorder beans against live stock and roast days, and every order becomes a confirmed record with one reference used by both sides, including in the WhatsApp confirmation and the payment.

**For whom:** the cafe buyer, one Primary User. Owners and admin of the roastery maintain the catalogue, stock, and prices; they are operators of the record, not users of the journey.

**The main action:** submit a wholesale bean reorder, completable in about two minutes from a phone, starting from the buyer's usual order.

**The journey in short:** catalogue with stock and roast day, reorder from the usual order, itemised summary, submission returning an order reference and delivery day, the same confirmation in WhatsApp, and payment quoting the reference. Full specification in `04-journey-ia.md`.

**Content and proof each step needs:** the catalogue's stock and roast days, maintained by the admin after each roast day; the wholesale price list, owned by the owner; confirmation wording, approved by the owner. No testimonials or named-cafe proof are to be used until permission exists.

**Existing systems and integration points:** WhatsApp (outbound order confirmation carrying the order reference), admin roast schedule and stock ledger, and manual bank transfer verification matched by order reference.

**Manual re-entry eliminated:** buyers no longer re-send cafe name, delivery address, or usual items in chat, and the admin no longer recaps WhatsApp threads by hand each evening.

**Operational and failure constraints:** if WhatsApp confirmation delivery fails or is delayed, the on-screen order reference and My Orders record remain the authoritative record for both buyer and admin.

**Anti-scope, binding on the build:** no retail shop, no cafe management features, no delivery tracking, no custom roast profiling, no payment gateway in this version. Full list in `03-business-ux-strategy.md`.

**Open risks the builder must not silently resolve:** quantity fields must reject zero and negative values; the catalogue grouping must stay easy to re-cut by origin if card sorting later disagrees; if stock updating cannot be kept up operationally, the stock display must be softened rather than left to mislead.
