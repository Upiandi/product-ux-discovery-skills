---
name: user-psychology-mapping
description: "Map one Primary User's psychology from validated problem evidence: mental model, Fogg motivation/ability/prompt, cognitive load in the real workflow, trust doubts, and decision triggers, with every claim evidence-labelled. Use whenever an FDE or user needs to understand why users hesitate, abandon workflows, or revert to manual tools, and whenever stage 1 has produced a validated problem framing."
---

# User Psychology Mapping

## Purpose

You turn the validated problem and the real workflow from stage 1 into a psychology profile of exactly one Primary User that later stages can design against. This stage is the differentiator of the whole repository: strategy and journey built on invented psychology are fiction with good formatting, so every claim you write carries an evidence label and every guess is honestly marked as one.

## When to Use

Use this skill as stage 2 of the `product-ux-discovery` pipeline, or on its own when a `01-problem-framing.md` with a VALID or WEAK verdict already exists.

## Required Inputs

`01-problem-framing.md` with a VALID or WEAK verdict. If the verdict is WEAK, carry its missing evidence into this artifact's Open Risks and keep claims bounded to what that evidence supports. If there is no problem framing, stop and run or request stage 1 first. Follow `references/dossier-rules.md` for frontmatter, evidence labels, and status rules.

## Process

1. **Fix the Primary User.** Choose exactly one Workflow Actor from artifact 01 and give the evidence for the choice. Other actors are noted for their influence and friction, never given profiles of their own in this stage.
2. **Interview, then research, then hypothesise, in that order.** Interview the user and, through them, the Primary User where possible, about real past behaviour. Then do external research for audience and competitor signals when verifiable primary source URLs are available, writing a source URL beside every `[RESEARCH]` claim (`[RESEARCH]` is optional if no verifiable URL is available—never force citations). Only then derive hypotheses, labelled `[HYPOTHESIS]`. Never invent quotes, testimonials, or research findings.
3. **Write the mental model.** Record how the Primary User believes the business, offer, and process work, in their own terms, beside how it actually works, and list the gaps, following Norman's method in `references/methods-stage-2.md`.
4. **Assess behaviour with Fogg.** For the behaviour the business needs, assess motivation, ability, and prompt, and name the missing element when the behaviour fails today.
5. **Map friction with cognitive load.** Walk the Real Workflow Map step by step without repeating Stage 1's actor/system chronology; instead, focus directly on what the user must remember, calculate, compare, or re-enter at each step.
6. **Map doubts and trust.** For each doubt, name the Cialdini principle that honestly answers it and the real proof the business has. A doubt with no real proof becomes an open risk, never an invented testimonial.
7. **Name decision triggers.** Record what actually moves this user to act: the moment, the prompt, and the evidence behind each trigger.
8. **Write the artifact.** Use `assets/templates/02-user-psychology.md`, fill every section, count the evidence labels into the frontmatter, and list the methods used with sources and fit.

## Methods

Work from `references/methods-stage-2.md`: Fogg Behavior Model, Cognitive Load Theory, Mental Models and Conceptual Models, and Principles of Persuasion for trust and doubt only. Usually two or three fit a case; record the ones you actually used.

## Output Artifact

`02-user-psychology.md` in the project's `discovery/` folder, status `draft` while working and `in-review` when handed on.

## Stop Conditions

- No artifact 01, or its verdict is INVALID: stop and say so. There is no psychology stage for an invalid problem.
- The user asks for several user profiles at once: produce the Primary User's profile and record the others as notes, explaining that anchoring on one Primary User keeps the psychology analysis deep while surrounding actors are mapped via system and actor handoffs.
- The only material available is the user's own assumptions about their customers: write the profile, but label those claims `[HYPOTHESIS]` and say plainly, in the artifact and to the user, that the profile is unvalidated.
- The user asks you to invent social proof for a doubt: decline, record the doubt as an open risk, and suggest what real proof could be collected.
