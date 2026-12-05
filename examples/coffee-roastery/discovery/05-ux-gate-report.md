---
stage: 5
skill: pre-build-ux-gate
status: validated
created: 2026-12-06
updated: 2026-12-06
primary_user: "Cafe buyer (owner or purchasing staff of a small cafe)"
main_action: "Submit a wholesale bean reorder"
methods_used:
  - Heuristic Evaluation
  - Cognitive Walkthrough
  - Baymard Institute Research Guidelines
evidence_counts:
  user_fact: 2
  field_evidence: 4
  research: 1
  hypothesis: 3
---
# UX Gate Report

## Checklist per Artifact

| Artifact | Present | Sections complete | Status |
| --- | --- | --- | --- |
| 01-problem-framing.md | Yes | Yes, all nine sections filled | validated |
| 02-user-psychology.md | Yes | Yes, all nine sections filled | validated |
| 03-business-ux-strategy.md | Yes | Yes, all seven sections filled, chosen option and choice date recorded | validated |
| 04-journey-ia.md | Yes | Yes, journey table complete with no GAP rows, all four edge cases designed | validated |

Frontmatter in all four artifacts follows the shared schema, and statuses are consistent with this report. [FIELD-EVIDENCE]

## Evidence Counts

Across artifacts 01 to 04, the gate counted the labels as declared in their frontmatter and found the counts accurate. [FIELD-EVIDENCE] The chosen value proposition in artifact 03 rests on the failure evidence in artifact 01 and the friction map in artifact 02, both labelled from the business's own material, and not on any claim labelled [HYPOTHESIS]. The main action likewise rests on the owner's stated goal. [USER-FACT] Three hypotheses remain open in the dossier: that silence means confirmation in the buyer's mental model, that cafes with a house-bean identity care most about this offer, and that buyers may accept a reorder prompt. None of the three supports the value proposition or the main action, and the journey in artifact 04 does not use the third one at all. [FIELD-EVIDENCE]

## Method Audit

Every method named in artifacts 01 to 04 exists in the validated methods library under the same name: The Mom Test, Five Whys, and Jobs To Be Done in artifact 01; Fogg Behavior Model, Cognitive Load Theory, Mental Models and Conceptual Models, and the persuasion principles in artifact 02; Positioning, Value Proposition Canvas, and the Four Product Risks in artifact 03; Journey Mapping, Information Architecture, and Hick's Law in artifact 04. [FIELD-EVIDENCE]

The gate's own checks on artifact 04:

- **Heuristic Evaluation** (Nielsen, 1994): visibility of system status is served by the order state in My Orders and the immediate confirmation at step 5. Match with the real world is served by buyer language in the labels. One non-blocking finding: error prevention at step 4 would be stronger if quantity fields rejected zero and negative values in the specification itself; the specification currently relies on the itemised summary being reviewed before submission. Recorded as an open risk for the builder, not a blocker, because the summary check exists.
- **Cognitive Walkthrough** (Wharton et al., 1994): walking the journey as a first-time buyer, each step's correct action is visible, labelled in the buyer's language, and followed by visible progress, ending in the order reference. The walkthrough passes on the mental model in artifact 02, and inherits that model's one hypothesis, that silence means confirmation, which is recorded below.
- **Baymard Institute Research Guidelines**: the catalogue and form areas were checked where they genuinely apply to a wholesale catalogue and order form: product listing information completeness and form field clarity. Stock and roast day on every variant answers the listing completeness check. [RESEARCH] (https://baymard.com/research) Areas covering consumer checkout and account creation do not apply to a partner reorder flow and were skipped, as the method requires.

## Verdict

**PASS WITH RISKS**, 2026-12-06. Nothing blocks the build. Risks remain, listed below, and none of them is carried by the value proposition or the main action.

## Blocking Issues

None.

## Open Risks

- The buyer's believed model, that silence means confirmation, is a hypothesis; the design closes the gap with an explicit confirmation either way, so the risk is mitigated by the design rather than resolved by evidence. [HYPOTHESIS]
- Catalogue grouping by cafe role is unvalidated by card sorting; the builder should keep the grouping data-driven so it can be re-cut by origin without a redesign. [HYPOTHESIS]
- Quantity fields should reject zero and negative values in the built form, per the heuristic finding above.
- Stock accuracy depends on the admin updating after each roast day; if that habit fails, the journey's strongest proof becomes its largest lie, and the owner has accepted this operational risk knowingly. [USER-FACT]

## Override Record

Empty. No override was needed or requested.
