# Contributing

Thank you for helping improve these skills. This repository has strong opinions, and contributions are expected to keep them. Please read this before opening a pull request.

## The rules that do not bend

1. **No fabricated evidence, ever.** Not in artifacts, not in examples, not in test outputs. If a contribution adds a testimonial, a statistic, or a research claim, it must be real and sourced, or labelled `[HYPOTHESIS]`.
2. **Methods enter the library only through maintainer review.** A new method needs a source that fits one of the three source categories in `references/validated-methods.md` (research, research institution, expert practitioner), a short procedure, what must be recorded, and its limits. Open an issue with the Method Proposal template first. Pull requests that add a method directly, without an approved proposal, will be closed.
3. **Decisions that belong to the human stay with the human.** No change may make an agent choose the value proposition, override a gate FAIL, or skip a stage. Pull requests that soften a hard rule will be declined, however convenient the change looks.
4. **Every behaviour change runs the evals.** If you change a `SKILL.md`, a template, or the dossier rules, run the prompts in `tests/evals.md` that cover the affected skill, with the skill and against the baseline, and report the results in the pull request. A change that fixes one prompt while breaking another is not ready.

## What kinds of contributions are most welcome

- **Deviation reports.** You ran a skill on a real project and the agent did something the skill forbids, or failed to do something it requires. These are gold: they become new eval prompts. Use the Agent Deviation issue template.
- **New eval prompts.** Realistic prompts, especially refusal cases, with deterministic assertions.
- **Template and validator fixes.** The validator is Python 3 standard library only; keep it that way.
- **Additional golden examples.** A complete dossier from a new integrated-system domain (beyond the three shipped examples), passing the validator with zero errors.
- **Wording fixes.** Instructions a model demonstrably misreads. Show the misreading if you can.

## Process

1. Open an issue first for anything larger than a wording fix, so the direction can be agreed before work is done.
2. Keep pull requests small and single-purpose. One skill, one template, or one method per pull request.
3. Update `CHANGELOG.md` under an Unreleased heading, and update the glossary or the relevant ADR if your change touches a defined term or a recorded decision.
4. Match the existing style: repository files in English, artifact section headings exactly as the templates define them, `SKILL.md` files following the seven-section structure, and `python3 -m unittest discover -s tests -v` passing before opening a PR.

## Versioning

One semantic version for the whole repository. Maintainers tag releases; contributors do not bump versions in pull requests.

## License

By contributing, you agree that your contribution is licensed under the repository's MIT license.
