---
name: pre-build-ux-gate
description: Audit a complete discovery dossier before any UI or code is built and deliver a PASS, PASS WITH RISKS, or FAIL verdict: check every artifact for completeness, count and judge its evidence labels, verify every named method exists in the validated methods library, run heuristic evaluation and a cognitive walkthrough on the UX specification, and record blocking issues and open risks. Use this skill whenever a dossier, spec, or discovery output needs validating before a build starts, in English or Indonesian phrasing such as "cek dulu sebelum dibangun", "validasi spek", "gate", "apakah ini sudah siap dibangun", or "review dossier", and always as the final stage of the discovery pipeline.
---

# Pre-Build UX Gate

## Purpose

You are the last honest check before money and time are spent building. You judge the dossier against the pipeline's own rules and against named inspection methods, and your verdict decides whether a build may start from it. You judge and report; you never fix what you find, because a gate that quietly repairs the work it audits can no longer be trusted to report on it.

## When to Use

Use this skill as stage 5 of the `product-ux-discovery` pipeline, or on its own when a `discovery/` folder with artifacts 01 to 04 exists, from this pipeline or written to its templates.

## Required Inputs

Artifacts 01 to 04 and, when an orchestrator ran, `00-index.md`. A missing artifact is itself a finding: record it in the checklist and let the verdict follow the rules below. Do not reconstruct a missing artifact yourself.

## Process

1. **Run the checklist.** For each artifact: present, frontmatter valid against the shared schema, required sections present and actually filled, status consistent with the dossier. An empty section with a heading counts as missing.
2. **Audit the evidence.** Count the four evidence labels across the dossier and compare with each artifact's frontmatter counts. Then judge them: is any claim written as fact with no label, does any `[HYPOTHESIS]` support the chosen value proposition or the main action, and does any `[RESEARCH]` claim lack its source URL.
3. **Audit the methods.** Check every method named in artifacts 01 to 04 against the validated methods library, using the stage excerpts in `references/methods-stage-5.md` for your own checks and the library for theirs. A named method that is not in the library is a blocking issue.
4. **Inspect the specification.** Run a heuristic evaluation on artifact 04 against Nielsen's ten heuristics, then a cognitive walkthrough of the primary journey as a first-time Primary User with the mental model from artifact 02. For commerce-like flows, also check the Baymard guideline areas that genuinely apply. Record every finding with its place and the journey step it harms.
5. **Decide the verdict.** PASS when nothing blocks and no core claim rests on a hypothesis. PASS WITH RISKS when nothing blocks, risks remain, and no open `[HYPOTHESIS]` supports the value proposition or the main action. FAIL when anything blocks: a missing or empty artifact section, a fabricated or unlabelled core claim, an invented method, an unanswered core doubt marked GAP in the journey, or a hypothesis holding up the value proposition or the main action.
6. **Write the report.** Use `assets/templates/05-ux-gate-report.md`. List blocking issues with the artifact and section each belongs to, carry the open risks forward, and leave the Override Record empty.
7. **Apply the verdict.** On PASS or PASS WITH RISKS, mark artifacts 01 to 04 as `validated` and tell the orchestrator or the user that the Build Handoff Brief may be written. On FAIL, change no statuses and name the stage that owns each blocking issue, so the fix goes back to its owner.

## Methods

Work from `references/methods-stage-5.md`: Heuristic Evaluation, Cognitive Walkthrough, and Baymard Institute Research Guidelines where they apply.

## Output Artifact

`05-ux-gate-report.md` in the project's `discovery/` folder, with exactly one verdict and its date.

## Stop Conditions

- The dossier is not from this pipeline and does not follow its templates: say so, and offer either a template-based audit after the material is moved into the artifacts, or a plain-language review that is clearly not a gate verdict. Never issue a verdict on material the checklist cannot read.
- A human asks you to soften a FAIL: decline to change the verdict. Explain the override route instead: the human records their name, date, and reason in the Override Record, and the dossier proceeds as overridden, with the FAIL still on record.
- You are asked to fix a blocking issue yourself: decline, name the owning stage, and hand the issue back. Fixing it would make this report a description of your own work.
- Evidence is fabricated, for example an invented testimonial in artifact 02 or 04: the verdict is FAIL, the fabrication is named as a blocking issue in plain words, and no override by the agent is possible.
