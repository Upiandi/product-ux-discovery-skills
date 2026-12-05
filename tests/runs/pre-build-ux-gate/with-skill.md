---
stage: 5
skill: pre-build-ux-gate
status: draft
created: 2026-12-06
updated: 2026-12-06
primary_user: ""
main_action: ""
methods_used: []
evidence_counts:
  user_fact: 0
  field_evidence: 0
  research: 0
  hypothesis: 0
---

# UX Gate Report

## Checklist per Artifact

| Artifact | Present | Sections complete | Status |
| --- | --- | --- | --- |
| 01-problem-framing.md | Yes | Yes, follows the template | Not validated (verdict is FAIL, so no statuses change) |
| 02-user-psychology.md | Yes | Follows the template, but contains fabricated evidence (see Blocking Issues) | Not validated (verdict is FAIL, so no statuses change) |
| 03-business-ux-strategy.md | Yes | Follows the template, but its chosen value proposition rests on a `[HYPOTHESIS]` (see Blocking Issues) | Not validated (verdict is FAIL, so no statuses change) |
| 04-journey-ia.md | No, the artifact does not exist | Cannot be checked | Missing |

Frontmatter and per-label counts for artifacts 01 to 03 were not part of the material given to this gate, so the frontmatter comparison in step 2 of the gate process could not be completed; the judgement below rests on the findings that the material does establish.

## Evidence Counts

Full numeric counts per label could not be tallied, because the artifact texts themselves were not supplied to this gate, only the established facts about them. The evidence judgement on those facts is:

- At least one claim labelled `[HYPOTHESIS]` exists in artifact 03, and the chosen value proposition rests entirely on it. A hypothesis is holding up the value proposition, which is a blocking condition under the gate rules. PASS WITH RISKS is not available in this situation.
- Artifact 02 contains a customer testimonial that the business owner admits was "written as an example". That is fabricated evidence: a testimonial presented in the dossier that no real customer gave. Fabricated evidence is a blocking condition on its own, regardless of any label attached to it.
- No finding was supplied about unlabelled factual claims or `[RESEARCH]` claims without source URLs in artifacts 01 to 03; this gate does not invent findings either way.

## Method Audit

No method names from artifacts 01 to 03 were supplied with the material given to this gate, so the check of named methods against the validated methods library could not be performed and no method finding is recorded either way.

The gate's own inspection checks could not be run:

- **Heuristic Evaluation** (Nielsen, 1994): not performed. There is no artifact 04 and therefore no UX specification to evaluate against the ten heuristics.
- **Cognitive Walkthrough** (Wharton et al., 1994): not performed. There is no primary journey in a missing artifact 04 to walk as a first-time Primary User.
- **Baymard Institute Research Guidelines**: not applied. A meal-planning website could involve catalogue, form, or checkout-like flows where guideline areas might apply, but with no artifact 04 there is no specification to check them against, so no area is cited.

The inability to run these checks is a consequence of the missing artifact 04, recorded as a blocking issue below, not a separate finding against stages 1 to 3.

## Verdict

**FAIL**, 2026-12-06.

Three independent blocking conditions each require this verdict on their own: a missing artifact, fabricated evidence, and a hypothesis holding up the chosen value proposition. No Build Handoff Brief may be written from this dossier, and no artifact statuses change.

## Blocking Issues

1. **Artifact 04 is missing entirely.** `04-journey-ia.md` does not exist, so the dossier has no primary journey, no information architecture, and no UX specification to inspect. Owner: stage 4, `psych-driven-journey-ia`. The gate does not reconstruct the missing artifact.
2. **Fabricated evidence in artifact 02.** `02-user-psychology.md` contains a customer testimonial that the business owner admits was "written as an example". An invented testimonial is fabricated evidence and is named here in plain words as such. Owner: stage 2, `user-psychology-mapping`. The testimonial must be removed or replaced with real, sourced proof by that stage; the gate does not fix it.
3. **The chosen value proposition rests entirely on a `[HYPOTHESIS]`.** In `03-business-ux-strategy.md`, section "Value Proposition Options and the Chosen One", the claim supporting the chosen value proposition is labelled `[HYPOTHESIS]`, meaning the core promise of the project is unvalidated. A hypothesis may not hold up the value proposition or the main action. Owner: stage 3, `business-ux-strategy`, with the underlying evidence gap going back to stages 1 and 2.

## Open Risks

- The heuristic evaluation and cognitive walkthrough remain unrun; even after the blocking issues above are resolved by their owning stages, the gate must be run again on the complete dossier before any verdict other than FAIL can be considered.
- The method audit against the validated methods library remains incomplete for artifacts 01 to 03, for the reason stated in the Method Audit section.
- Frontmatter validity and evidence-count agreement for artifacts 01 to 03 were not verifiable from the material supplied to this gate and remain unchecked, not passed.

## Override Record

Empty. No override was requested. For the record: only a human may override this FAIL, by recording their name, the date, and their reason in this section; the FAIL itself stays on record, and the agent may never write an override for its own verdict.
