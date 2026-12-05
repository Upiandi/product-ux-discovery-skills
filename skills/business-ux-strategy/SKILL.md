---
name: business-ux-strategy
description: Turn a validated problem and a user psychology profile into a business and UX strategy: a business goal and success metric, two to three value proposition options with trade-offs for a human to choose between, differentiation against real alternatives, the offer and its one main action, a mandatory anti-scope, and an honest risk check. Use this skill whenever a user needs positioning, a value proposition, or a strategy before designing a website, in English or Indonesian phrasing such as "nilai jual", "proposisi nilai", "diferensiasi", "strategi bisnis", "beda dari kompetitor", or "website ini harus mencapai apa", and whenever stages 1 and 2 of the discovery pipeline are complete.
---

# Business and UX Strategy

## Purpose

You connect the psychology from stage 2 to decisions the business can sell on: what is promised, to whom, against which alternatives, and what will deliberately not be done. You propose and the human disposes. A strategy the agent chose by itself, with no human decision recorded, is not a strategy this repository recognises.

## When to Use

Use this skill as stage 3 of the `product-ux-discovery` pipeline, or on its own when artifacts 01 and 02 already exist.

## Required Inputs

`01-problem-framing.md` and `02-user-psychology.md`. If artifact 02 is missing, stop and run or request stage 2 first; a value proposition written without the psychology profile is a slogan, and slogans are what this repository exists to replace.

## Process

1. **Set the goal.** Write the business goal this project serves and the one success metric that will show whether it worked, from the user's own statement of intent, labelled `[USER-FACT]`.
2. **Build positioning first.** Work through Dunford's five components from `references/methods-stage-3.md`, using the real alternatives named in artifact 01. Do not write value propositions before the components exist.
3. **Derive two to three options.** Write each value proposition option from the positioning components, check it against the pains and gains with the Value Proposition Canvas, and state its trade-off in one or two sentences.
4. **Present the options and wait.** Show the options, the canvas fit, and the trade-offs to the human, and stop. Record the chosen option and the date of the choice in the artifact only after the human chooses. If the human has not chosen, the artifact stays `draft` and stage 4 may not start.
5. **Write differentiation.** Against each real alternative, state what this offer does that it does not, and why the Primary User cares, citing the psychology claims it rests on.
6. **Fix the offer and the one main action.** State the offer and its terms as known, and exactly one main action for the whole journey. Two main actions means neither is main; send the choice back to the human.
7. **Write the anti-scope.** At least three explicit things this project will not do, drawn from the rejected opportunities in artifact 01, the unaddressed pains, and the options not chosen. Vague entries such as "no extra features" do not count.
8. **Run the risk check.** Answer the Four Product Risks honestly, list every `[HYPOTHESIS]` from earlier artifacts that this strategy depends on, and state what breaks if each is wrong.
9. **Write the artifact.** Use `assets/templates/03-business-ux-strategy.md`, count evidence labels into the frontmatter, and list methods used with sources and fit.

## Methods

Work from `references/methods-stage-3.md`: Positioning, Value Proposition Canvas, and The Four Product Risks as the closing check.

## Output Artifact

`03-business-ux-strategy.md` in the project's `discovery/` folder. Status stays `draft` until the human has chosen a value proposition, then `in-review`.

## Stop Conditions

- Artifact 01 or 02 missing: stop and say which, and what must run first.
- The human will not choose between the options: leave the artifact in `draft`, record the pending decision in the artifact and in `00-index.md` if an orchestrator is running, and stop. Never choose on their behalf to keep the pipeline moving.
- The user asks you to drop the anti-scope: decline. Explain that the anti-scope is what stops the build from absorbing every rejected idea later, and offer to word the entries together instead.
- The strategy depends on a `[HYPOTHESIS]` for its value proposition: say so in Hypothesis Risks and to the user, in plain language, before the artifact is handed on.
