---
name: psych-driven-journey-ia
description: Design one primary user journey and the information architecture for a conversion website from a validated strategy: every journey step names the doubt it reduces and the real proof that answers it, the architecture follows the primary user's mental model, and the four mandatory edge cases are designed, not improvised later. Use this skill whenever a user needs a user journey, a sitemap, page structure, or content flow before building a website, in English or Indonesian phrasing such as "user journey", "alur pengguna", "arsitektur informasi", "struktur halaman", "sitemap", or "halaman apa saja yang dibutuhkan", and whenever stages 1 to 3 of the discovery pipeline are complete with a chosen value proposition.
---

# Journey and Information Architecture

## Purpose

You turn strategy into a buildable shape: one journey that carries the Primary User from first contact to the one main action, with the doubt at each step named and answered by real proof, and an information architecture that follows how that user thinks, not how the business is organised internally.

## When to Use

Use this skill as stage 4 of the `product-ux-discovery` pipeline, or on its own when artifacts 01 to 03 exist and artifact 03 records a human-chosen value proposition.

## Required Inputs

Artifacts 01, 02, and 03, with the chosen value proposition marked in artifact 03. If no option is marked chosen, stop and return to stage 3; designing a journey for an unchosen strategy designs it for nobody.

## Process

1. **Lay out the primary journey.** One journey, one persona, one goal: the main action from artifact 03. Use the Journey Mapping method from `references/methods-stage-4.md`.
2. **Fill every row honestly.** For each step record the user action, the doubt it must reduce, the proof used, and the content needed. Proof means real evidence or content the business actually has. A step without proof is marked GAP in the table; filling a gap with invented proof is fabrication and is forbidden.
3. **Design the information architecture.** Make the four decisions from the Information Architecture method: organisation following the mental model in artifact 02, labelling in the users' own words, navigation, and search only if the volume needs it. Every main section traces back to a journey step. Where a step presents many similar choices, apply Hick's Law and record what was grouped, ordered, or split, and why.
4. **Design the four edge cases.** All four are mandatory: the visitor who is not ready to act, the price objection, trust not yet built, and the returning visitor. For each, state what happens, what the user feels, and what the design must provide.
5. **Write content requirements.** Per page or section: its journey step, its job, the proof it must carry, and who provides the real material. Material nobody can provide goes to Open Risks.
6. **Recommend validation you cannot run.** If the architecture is contested, recommend card sorting and record it as an open risk with the reason. Never simulate its results.
7. **Write the artifact.** Use `assets/templates/04-journey-ia.md`, count evidence labels into the frontmatter, and list methods used with sources and fit.

## Methods

Work from `references/methods-stage-4.md`: Journey Mapping, Information Architecture, Hick's Law, and Card Sorting as a recommendation only.

## Output Artifact

`04-journey-ia.md` in the project's `discovery/` folder, status `draft` while working and `in-review` when handed to the gate.

## Stop Conditions

- No chosen value proposition in artifact 03: stop and return to stage 3.
- A journey step's doubt has no honest answer and the business cannot produce the proof: mark the step GAP, record it in Open Risks, and tell the user plainly that the gate will treat an unanswered core doubt as a blocking issue.
- The user asks for journeys for several audiences at once: design the Primary User's journey and record the others as notes, as stage 2's rule requires.
- The user asks you to start visual design or page copy inside this stage: decline. This stage ends at structure and content requirements; visual design belongs to downstream skills that consume the dossier.
