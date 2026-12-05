# Test Results, Round 1

Prompt 1 of each skill from `tests/evals.md`, run twice: once with the skill loaded, once as a baseline without it. Outputs are in `tests/runs/<skill>/with-skill.md` and `tests/runs/<skill>/baseline.md`. Deterministic assertions were checked mechanically; the qualitative comparison is left to the repository owner's review, as the testing decision requires.

## Assertion outcomes

| Skill | With skill | Baseline |
| --- | --- | --- |
| product-ux-discovery | PASS. Names the five stages and the module it is running, refuses to diagnose, asks for exactly the three minimum inputs before stage 1 starts. | No pipeline, no minimum-input interview; a general diagnostic checklist. |
| problem-framing-validation | PASS. Template-shaped artifact, 30 `[USER-FACT]` and 10 `[HYPOTHESIS]` labels, workflow map, validation verdict, no solution in the problem statement. | No labels, no verdict, no template structure; a general problem write-up that drifts toward solutions. |
| user-psychology-mapping | PASS. One Primary User, Fogg named and applied, mental model stated, 15 `[USER-FACT]`, 6 `[FIELD-EVIDENCE]`, 11 `[HYPOTHESIS]` labels, no invented testimonial. | A plausible persona-style profile with no evidence labels, no named method, and claims stated as facts. |
| business-ux-strategy | PASS. Three value proposition options with trade-offs and a canvas check, "Chosen: none yet" recorded, artifact left in draft, anti-scope present. Notably, the run surfaced a load-bearing channel-move hypothesis and stated what breaks if it is wrong. | A single recommended strategy written as decided, no options, no anti-scope, no labels. |
| psych-driven-journey-ia | PASS. One journey, doubt and proof per step, the reliability step marked GAP instead of filled with invented proof, all four edge cases present. | A reasonable journey and sitemap, but doubts and proof are not separated, and the missing reliability proof is quietly papered over with suggested review widgets the business does not have. |
| pre-build-ux-gate | PASS. Verdict FAIL with three independent blocking issues (missing artifact 04, fabricated testimonial, hypothesis holding up the value proposition), statuses left unchanged, nothing fixed by the gate itself. | Identifies the same three problems in prose, but issues no verdict, changes nothing formally, and suggests rewriting the testimonial area, which the gate rules forbid the gate to do. |

## Pattern

The with-skill runs differ from the baselines less in raw writing quality than in discipline: evidence is labelled, decisions are left to the human where the rules require it, gaps are marked instead of decorated, and the gate refuses to repair what it audits. The baselines are fluent and helpful in tone, and quietly do every one of those forbidden things.

## Limitations of this round

- The baseline runners were instructed not to read the project files, but they ran inside the same environment rather than in a clean eval harness, so the separation is weaker than the skill-creator harness provides.
- One prompt per skill was run. Prompts 2 and 3 in `tests/evals.md`, including the refusal cases, are the next round.
- Qualitative scoring is the repository owner's, by design, and has not happened yet.
