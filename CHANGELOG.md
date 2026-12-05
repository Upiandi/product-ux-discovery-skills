# Changelog

All notable changes to this repository are recorded here. The repository uses one semantic version for the whole set of skills.

## v0.1.0, 2026-12-06

First release.

- Six skills: the `product-ux-discovery` orchestrator and the five modules `problem-framing-validation`, `user-psychology-mapping`, `business-ux-strategy`, `psych-driven-journey-ia`, and `pre-build-ux-gate`, each with its artifact template and its own excerpt of the methods library.
- The validated methods library at `references/validated-methods.md`: 18 methods across the five stages, each with its source, procedure, and limits. Sources are grouped in three unranked categories (research, research institution, expert practitioner), all equally acceptable to the gate.
- The Discovery Dossier format: six Markdown artifacts in a `discovery/` folder, with a shared frontmatter schema, fixed English section headings, and the four evidence labels `[USER-FACT]`, `[FIELD-EVIDENCE]`, `[RESEARCH]`, and `[HYPOTHESIS]`.
- The validator at `scripts/validate_artifacts.py`, Python 3 standard library only.
- The golden example at `examples/coffee-roastery/`: a complete dossier for a fictional roastery, ending in a PASS WITH RISKS gate verdict and a Build Handoff Brief.
- Evaluation prompts for all six skills and the first round of with-skill versus baseline results in `tests/`.
- Design decisions recorded in `GLOSSARY.md` and `docs/adr/`.
