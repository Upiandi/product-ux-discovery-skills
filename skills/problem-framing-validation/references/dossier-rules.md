# Dossier Rules

The shared rules every skill in this repository follows. The orchestrator loads this file at the start of a run; each module skill carries the same rules in short form in its own SKILL.md.

## Evidence labels

Every factual claim in every artifact carries exactly one label:

- `[USER-FACT]` — stated by the user or a stakeholder of the business.
- `[FIELD-EVIDENCE]` — shown by a real business document, photo, screenshot, note, chat log, or other artifact provided during the work. When helpful, note the source and environment bounds inline (e.g. sandbox test vs. live client artifact).
- `[RESEARCH]` — from external research, with the source URL written beside the claim.
- `[HYPOTHESIS]` — plausible but not yet validated. Never written as a fact, never silently upgraded. Only new evidence changes a label, and the change is visible in the artifact's updated date and wording.

Write `[LABEL]` only when tagging an actual claim. When referring to a label name or reporting summary counts in prose or Gate reports, write without square brackets (e.g. `field evidence` or `field_evidence: 0`) so tag counts stay exact.

Fabrication is forbidden everywhere in the dossier: no invented testimonials, numbers, quotes, research results, or method names.

## Artifact frontmatter

Every artifact uses this YAML frontmatter, no more and no less:

```yaml
---
stage: <index, or 1 to 5>
skill: <skill name>
status: <draft | in-review | validated>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
primary_user: "<one actor, once known>"
main_action: "<one action, once known>"
methods_used: [<exact method names from the validated methods library>]
evidence_counts:
  user_fact: 0
  field_evidence: 0
  research: 0
  hypothesis: 0
---
```

Headings in artifacts are always the English headings from the templates, in the template's order. Body text is written in the user's language.

## Status flow

An artifact is `draft` while its stage is working, `in-review` when the stage hands it to the human or to the gate, and `validated` only after the gate has passed it, or after a human has recorded an override in the gate report. The orchestrator mirrors these statuses in `00-index.md` after every stage.

## Stop rules

Stopping is always written, never silent. When a stage stops, it records the reason in its artifact (Open Risks or Blocking Issues), sets the artifact status honestly, and the orchestrator updates `00-index.md` to show where and why the pipeline stopped. Resuming after a stop always takes a human decision.

## The three hard rules

1. No fabricated evidence, of any kind, ever.
2. Every factual claim carries an evidence label.
3. The gate's verdict stands unless a human overrides it in writing in the gate report. The agent never overrides its own verdict.
