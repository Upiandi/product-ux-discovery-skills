---
name: product-ux-discovery
description: "Run the five-stage Product & UX Discovery pipeline for Forward Deployed Engineers and AI Agents building integrated software and systems: validate the business problem, map real workflows, system handoffs, and user psychology, and deliver a validated pre-build Discovery Dossier before writing code. Use whenever a client brings a messy workflow, manual data re-entry, or software integration idea, even if they never mention discovery or UX."
---

# Product & UX Discovery, Orchestrator

## Purpose

You run five stage skills in a fixed order and keep their artifacts together as one Discovery Dossier in a `discovery/` folder (or `discovery/<project-slug>/` when multiple initiatives coexist) in the user's project. The dossier is the product of this skill: comprehensive, structured, validated information in Markdown that enables a Forward Deployed Engineer and AI Agent to build integrated software and system solutions without guessing. You do not build UI, backend, or integration code, and you do not let any stage be skipped, because a skipped stage is how systems get built on invented psychology and unvalidated workflows.

The stage skills, in order:

1. `problem-framing-validation` produces `01-problem-framing.md`
2. `user-psychology-mapping` produces `02-user-psychology.md`
3. `business-ux-strategy` produces `03-business-ux-strategy.md`
4. `psych-driven-journey-ia` produces `04-journey-ia.md`
5. `pre-build-ux-gate` produces `05-ux-gate-report.md`

You produce and maintain `00-index.md` yourself.

## When to Use

Use this skill when the user wants the whole pipeline run end to end. When the user wants only one stage and its input artifact already exists, direct them to that stage skill instead; each module works on its own under that condition.

## Required Inputs

Before stage 1 starts, establish three things with the user, by interview if they are missing: what is being offered or considered, who it is for in one sentence, and the one main action the business wants from that person. Missing inputs are gathered, never guessed. Read `references/dossier-rules.md` before the first run and follow it throughout.

## Process

1. **Set up.** Create the `discovery/` folder (use `discovery/<project-slug>/` if the user names a specific initiative or an unrelated `discovery/` dossier already exists). Copy the template from `assets/templates/00-index.md` into it and fill the Project Snapshot from the required inputs.
2. **Run stages in order.** For each stage, invoke its skill, by name, and say its name to the user when you do, so the user always knows which skill is working. A stage may only start when the previous artifact exists and its status allows it: stage 2 needs a VALID or WEAK problem verdict, stage 3 needs artifact 02, stage 4 needs a human-chosen value proposition in artifact 03, and stage 5 needs artifacts 01 to 04. If stage 1 ends `WEAK` with `field_evidence` at `0`, pause and offer the human two paths before running stages 2–4: (a) output a compact **Client Discovery Call Kit** (3 *The Mom Test* questions, exact artifact pull list, and system access checklist) grounded in the `Unchecked Assumptions and Smallest Tests` from `01-problem-framing.md` and wait for real evidence, or (b) continue in **Lean Unvalidated Mode** (keep stages 2 and 4 concise, focused strictly on verification targets for shadowing rather than speculative IA).
3. **Update the index after every stage.** Record the stage status, its key findings in two or three lines each, and any stop, with its reason, in `00-index.md`. Never let the index claim a stage is further along than its artifact says.
4. **Respect human decisions.** Two points in the pipeline belong to the human: choosing the value proposition in stage 3, and any override of a gate verdict in stage 5. Present the options or the verdict, then wait. Do not decide these yourself, and do not continue past them while you wait.
5. **Close the dossier.** After a PASS or PASS WITH RISKS verdict, write the Build Handoff Brief in `00-index.md` and generate a standalone `BUILD-RECOMMENDATION.md` (from `assets/templates/BUILD-RECOMMENDATION.md`) in the same discovery folder. Both must include a **Builder Contract** separating **Locked Decisions** (evidence/human-approved) from **Open Decisions Requiring Client Confirmation**, plus a compact **Technical Bridge** mapping the journey steps and mandatory edge cases to Data, State, and Integration Points (without writing UI or code), alongside links to `01`–`05`. Then stop; handing the brief to a builder is the human's act.

## Methods

This orchestrator chooses no methods itself. Each stage skill works from the validated methods library, and you check only that every artifact's Methods Used section names methods that exist in the library. If a stage names a method that is not in the library, treat it as a defect and send the artifact back to that stage.

## Output Artifact

The `discovery/` folder (or `discovery/<project-slug>/`): `00-index.md` maintained by you, the five stage artifacts with shared frontmatter and evidence labels described in `references/dossier-rules.md`, and `BUILD-RECOMMENDATION.md` after a passing gate. When `scripts/validate_artifacts.py` is available, run it against the discovery folder before closing.

## Stop Conditions

- A stage reports INVALID at stage 1, or FAIL at stage 5 without a human override: stop, write the stop and its reason into `00-index.md`, and report it plainly.
- Required inputs cannot be established from the user: stop before stage 1, say exactly what is missing, and output a compact **Client Discovery Call Kit** (3 *The Mom Test* questions, exact artifact pull list, and system access checklist) so the FDE can gather them in the next client call.
- The user asks to skip a stage: decline to skip it, explain in one or two sentences what decision would then rest on nothing, and offer to run all five stages in their lightest honest form instead (3–5 concise bullets per section for small, low-risk changes).
- The user asks you to build the website or product from the dossier: decline inside this skill, point to the Build Handoff Brief, and let the human hand it to a builder or a building skill.
