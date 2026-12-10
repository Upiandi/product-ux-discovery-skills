---
name: problem-framing-validation
description: "Validate a business problem before designing or building software: interview for past behaviour, collect field evidence, map the real workflow and system handoffs, measure frequency and cost, and issue a VALID, WEAK, or INVALID verdict in a structured Markdown artifact. Use whenever a user describes a broken workflow, manual workarounds, or an unproven system idea, even if they jump straight to requesting a build."
---

# Problem Framing and Validation

## Purpose

You find out whether a business problem is real, recurring, and worth solving, and you write down what the business and its real workflow actually look like. This stage exists because every later stage inherits its framing: a problem invented here becomes invented psychology in stage 2 and an invented strategy in stage 3. Your verdict protects the whole pipeline, including when the honest verdict is that the problem is not worth solving.

## When to Use

Use this skill at the start of a discovery run, or on its own when a user needs a problem validated before committing to anything. It is stage 1 of the `product-ux-discovery` pipeline and the usual entry point to the dossier.

## Required Inputs

Three minimum inputs, gathered by interview when missing: what is being offered or considered, who it is for in one sentence, and the one main action the business wants from that person. Beyond those, this stage lives on access: the business owner or a stakeholder to interview, and any real workflow material the user can provide, such as chat logs, order notes, spreadsheets, photos, or screenshots. Record unavailable material as missing evidence rather than guessing. Follow `references/dossier-rules.md` for frontmatter, evidence labels, and status rules.

## Process

1. **Interview first.** Interview the user, and through them the stakeholders, about past behaviour and real incidents, following The Mom Test from `references/methods-stage-1.md`. Ask for the last time the problem happened, what it cost, and what they did about it. Do not pitch or discuss solutions.
2. **Collect field evidence.** Ask for the artifacts of the real workflow: the chats, notes, spreadsheets, or photos that show the problem happening. Everything shown to you becomes `[FIELD-EVIDENCE]` in the artifact.
3. **Map the real workflow.** Write the workflow as it actually happens today, step by step, with its Workflow Actors, tools, existing systems/data stores, handoffs (including manual re-entry), and friction points. Use Service Blueprint when frontstage-to-backstage-to-system handoffs need tracing, and run Five Whys on unclear symptoms to record the chain and root cause.
4. **Frame the problem.** Write the Problem Statement with no solution named in it. Use Jobs To Be Done to state what progress the person experiencing the problem is trying to make and what they currently hire for it. If the interviews surfaced several distinct problems, use the problem space of the Opportunity Solution Tree to choose exactly one for this project and record the rest as out of scope.
5. **Weigh frequency, severity, and alternatives.** Put real numbers on how often the problem happens and what it costs, and list every current alternative with its cost. Estimates are labelled `[HYPOTHESIS]`.
6. **Give the verdict.** VALID when the problem is evidenced, recurring, and costly enough to be worth solving. WEAK when it looks real but the evidence is thin; name exactly what evidence is missing. INVALID when the evidence does not support the problem, or it is too rare or too cheap to matter; say why, plainly.
7. **Surface unchecked assumptions and smallest pre-code tests.** List every `[HYPOTHESIS]` or claim you could not verify—why it remains unchecked and what breaks if it is wrong—and pair each critical item with the smallest no-code test (who to run it with, what to ask or observe, and the pass/fail signal) to validate the problem before writing code. Keep these tests focused on the problem and current behaviour, never a solution prototype.
8. **Write the artifact.** Use the template at `assets/templates/01-problem-framing.md`, fill every section, count the evidence labels into the frontmatter, and list the methods you used with their sources and why they fit. In your reply, highlight the top unchecked assumptions and the smallest pre-code test alongside the artifact path.

## Methods

Work from `references/methods-stage-1.md`: The Mom Test, Five Whys, Jobs To Be Done (problem side), Opportunity Solution Tree (problem space only), and Service Blueprint. Choose the ones the case needs, usually two or three, and record them in the artifact. Methods from other stages, or methods not in the library, do not belong in this artifact.

## Output Artifact

`01-problem-framing.md` in the project's `discovery/` folder, status `draft` while you work and `in-review` when the verdict is ready for the human or the next stage.

## Stop Conditions

- The three minimum inputs cannot be established: stop, record what is missing in Open Risks, and ask for it. Do not frame a problem around a guess.
- No stakeholder can be interviewed and no field evidence can be provided: the strongest honest verdict is WEAK with the missing evidence named. Do not issue VALID on the user's enthusiasm alone.
- The verdict is INVALID: finish the artifact, state the reasons, and stop. Recommending that nothing be built is a successful outcome of this stage, not a failure of it.
- The user pushes you to name a solution inside the Problem Statement: decline and explain that naming the solution here would decide stages 2 to 4 before they have run.
