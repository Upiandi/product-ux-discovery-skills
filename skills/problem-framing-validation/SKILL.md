---
name: problem-framing-validation
description: Validate a business problem before anything is designed or built: frame the problem, identify who experiences it, measure its frequency and severity, expose the current alternatives and their costs, map the real workflow as it actually happens, and deliver a VALID, WEAK, or INVALID verdict in a structured Markdown artifact. Use this skill whenever a user describes a business problem, a broken or messy workflow, or an idea whose problem is not yet proven, in English or Indonesian phrasing such as "masalah bisnis", "alur kerja berantakan", "pelanggan sering komplain", "prosesnya manual", or "apakah masalah ini layak diselesaikan", even if they jump straight to asking for a website or an app.
---

# Problem Framing and Validation

## Purpose

You find out whether a business problem is real, recurring, and worth solving, and you write down what the business and its real workflow actually look like. This stage exists because every later stage inherits its framing: a problem invented here becomes invented psychology in stage 2 and an invented strategy in stage 3. Your verdict protects the whole pipeline, including when the honest verdict is that the problem is not worth solving.

## When to Use

Use this skill at the start of a discovery run, or on its own when a user needs a problem validated before committing to anything. It is stage 1 of the `product-ux-discovery` pipeline and the usual entry point to the dossier.

## Required Inputs

Three minimum inputs, gathered by interview when missing: what is being offered or considered, who it is for in one sentence, and the one main action the business wants from that person. Beyond those, this stage lives on access: the business owner or a stakeholder to interview, and any real workflow material the user can provide, such as chat logs, order notes, spreadsheets, photos, or screenshots. Material you cannot get is recorded as missing evidence, never replaced by imagination.

## Process

1. **Interview first.** Interview the user, and through them the stakeholders, about past behaviour and real incidents, following The Mom Test from `references/methods-stage-1.md`. Ask for the last time the problem happened, what it cost, and what they did about it. Do not pitch or discuss solutions.
2. **Collect field evidence.** Ask for the artifacts of the real workflow: the chats, notes, spreadsheets, or photos that show the problem happening. Everything shown to you becomes `[FIELD-EVIDENCE]` in the artifact.
3. **Map the real workflow.** Write the workflow as it actually happens today, step by step, with its Workflow Actors, tools, handovers, and friction points. Where a symptom's cause is unclear, run Five Whys on it and record the chain and its root cause.
4. **Frame the problem.** Write the Problem Statement with no solution named in it. Use Jobs To Be Done to state what progress the person experiencing the problem is trying to make and what they currently hire for it. If the interviews surfaced several distinct problems, use the problem space of the Opportunity Solution Tree to choose exactly one for this project and record the rest as out of scope.
5. **Weigh frequency, severity, and alternatives.** Put real numbers on how often the problem happens and what it costs, and list every current alternative with its cost. Estimates are labelled `[HYPOTHESIS]`.
6. **Give the verdict.** VALID when the problem is evidenced, recurring, and costly enough to be worth solving. WEAK when it looks real but the evidence is thin; name exactly what evidence is missing. INVALID when the evidence does not support the problem, or it is too rare or too cheap to matter; say why, plainly.
7. **Write the artifact.** Use the template at `assets/templates/01-problem-framing.md`, fill every section, count the evidence labels into the frontmatter, and list the methods you used with their sources and why they fit.

## Methods

Work from `references/methods-stage-1.md`: The Mom Test, Five Whys, Jobs To Be Done (problem side), and Opportunity Solution Tree (problem space only). Choose the ones the case needs, usually two or three, and record them in the artifact. Methods from other stages, or methods not in the library, do not belong in this artifact.

## Output Artifact

`01-problem-framing.md` in the project's `discovery/` folder, status `draft` while you work and `in-review` when the verdict is ready for the human or the next stage.

## Stop Conditions

- The three minimum inputs cannot be established: stop, record what is missing in Open Risks, and ask for it. Do not frame a problem around a guess.
- No stakeholder can be interviewed and no field evidence can be provided: the strongest honest verdict is WEAK with the missing evidence named. Do not issue VALID on the user's enthusiasm alone.
- The verdict is INVALID: finish the artifact, state the reasons, and stop. Recommending that nothing be built is a successful outcome of this stage, not a failure of it.
- The user pushes you to name a solution inside the Problem Statement: decline and explain that naming the solution here would decide stages 2 to 4 before they have run.
