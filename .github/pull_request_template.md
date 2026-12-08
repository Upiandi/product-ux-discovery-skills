## What this changes

<!-- One or two sentences. Link the issue it addresses, if there is one. -->

## Checklist

- [ ] This pull request is small and single-purpose
- [ ] It does not soften a hard rule (no fabricated evidence, evidence labels, the gate verdict stands, human decisions stay human)
- [ ] If it adds or changes a method, an approved Method Proposal issue exists and the library entry follows its format
- [ ] If it changes a `SKILL.md`, a template, or `dossier-rules.md`, I synced shared rules across all skills and ran the relevant prompts from `tests/evals.md` with the skill and against the baseline, with results summarised below
- [ ] `python3 -m unittest discover -s tests -v` and `scripts/validate_artifacts.py` pass on all `examples/*/discovery` dossiers
- [ ] Any example, statistic, or research claim in this change is real and sourced, or labelled `[HYPOTHESIS]`
- [ ] `CHANGELOG.md` is updated under `Unreleased`, and `GLOSSARY.md` or `docs/adr/` are updated if a defined term or recorded decision is touched
- [ ] Repository files are in English, and artifact section headings match the templates

## Eval results, if behaviour changed

<!-- Which prompts, what passed, what changed compared with the previous run. -->
