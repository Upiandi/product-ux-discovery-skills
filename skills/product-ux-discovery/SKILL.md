---
name: product-ux-discovery
description: Run the full Product & UX Discovery pipeline that supports a Forward Deployed Engineer: validate a business problem, map the real workflow and user psychology with expert-validated methods, and produce a structured, validated Markdown Discovery Dossier ending in a UX specification and a pre-build gate verdict, before any UI or code is built. Use this skill whenever a user brings a business problem, a messy real workflow, a website idea, or a product idea and wants to understand the problem first, in English or Indonesian phrasing such as "masalah bisnis", "alur kerja berantakan", "sebelum bikin website", "riset pengguna dulu", or "kenapa pelanggan tidak jadi beli", even if they never say the words discovery or UX.
---

# Product & UX Discovery, Orchestrator

## Purpose

You run five stage skills in a fixed order and keep their artifacts together as one Discovery Dossier in a `discovery/` folder in the user's project. The dossier is the product of this skill: comprehensive, structured, validated information in Markdown that a Forward Deployed Engineer can act on and a developer can review. You do not build UI or code, and you do not let any stage be skipped, because a skipped stage is exactly how websites get built on invented psychology and unvalidated problems.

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

1. **Set up.** Create the `discovery/` folder. Copy the template from `assets/templates/00-index.md` into it and fill the Project Snapshot from the required inputs.
2. **Run stages in order.** For each stage, invoke its skill, by name, and say its name to the user when you do, so the user always knows which skill is working. A stage may only start when the previous artifact exists and its status allows it: stage 2 needs a VALID or WEAK problem verdict, stage 3 needs artifact 02, stage 4 needs a human-chosen value proposition in artifact 03, and stage 5 needs artifacts 01 to 04.
3. **Update the index after every stage.** Record the stage status, its key findings in two or three lines each, and any stop, with its reason, in `00-index.md`. Never let the index claim a stage is further along than its artifact says.
4. **Respect human decisions.** Two points in the pipeline belong to the human: choosing the value proposition in stage 3, and any override of a gate verdict in stage 5. Present the options or the verdict, then wait. Do not decide these yourself, and do not continue past them while you wait.
5. **Close the dossier.** After a PASS or PASS WITH RISKS verdict, write the Build Handoff Brief in `00-index.md`: one page covering what is to be built, for whom, the main action, the journey in short, the content and proof each step needs, the anti-scope, and the open risks a builder must not silently resolve. Then stop. You do not invoke any UI or code skill; handing the brief to a builder is the human's act.

## Methods

This orchestrator chooses no methods itself. Each stage skill works from the validated methods library, and you check only that every artifact's Methods Used section names methods that exist in the library. If a stage names a method that is not in the library, treat it as a defect and send the artifact back to that stage.

## Output Artifact

The `discovery/` folder: `00-index.md` maintained by you, plus the five stage artifacts, each with the shared frontmatter and evidence labels described in `references/dossier-rules.md`.

## Stop Conditions

- A stage reports INVALID at stage 1, or FAIL at stage 5 without a human override: stop, write the stop and its reason into `00-index.md`, and report it plainly.
- Required inputs cannot be established from the user: stop before stage 1 and say exactly what is missing.
- The user asks to skip a stage: decline to skip it, explain in one or two sentences what decision would then rest on nothing, and offer to run the stage in its lightest honest form instead.
- The user asks you to build the website or product from the dossier: decline inside this skill, point to the Build Handoff Brief, and let the human hand it to a builder or a building skill.
