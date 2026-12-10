# Changelog

All notable changes to this repository are recorded here. The repository uses one semantic version for the whole set of skills.

## v0.2.3, 2026-12-10

Patch release adding explicit unchecked-assumption surfacing and smallest pre-code problem tests to Stage 1.

- **Stage 1 (`problem-framing-validation`):** Added `## Unchecked Assumptions and Smallest Tests` to `01-problem-framing.md` and updated `SKILL.md` so unverified `[HYPOTHESIS]` claims list what breaks if wrong alongside the smallest no-code test of the problem and current behaviour (never a solution prototype), and are highlighted in the chat summary.
- **Orchestrator (`product-ux-discovery`):** Aligned the Stage 1 `WEAK` (`field_evidence: 0`) `Client Discovery Call Kit` prompt to draw directly from `Unchecked Assumptions and Smallest Tests` in `01-problem-framing.md`.
- **Validator, Examples & Evals:** Required `Unchecked Assumptions and Smallest Tests` in `scripts/validate_artifacts.py` (and its bundled copy), added `test_missing_unchecked_assumptions_section_fails` in `tests/test_validate_artifacts.py`, synced all three golden examples under `examples/`, and added Prompt 4 to `tests/evals.md`.
- **Thanks:** This release was shaped by feedback on Threads from [@trycentinela](https://www.threads.net/t/DgsbcqbG5pi) and [@bea.isystem](https://www.threads.net/t/Dgtw0vigpCz).

## v0.2.2, 2026-12-08

Patch release fixing standalone validator packaging and `[RESEARCH]` label matching.

- **Standalone Methods Library:** Bundled `references/validated-methods.md` inside `skills/product-ux-discovery/references/` with an automated sync test so `validate_artifacts.py` runs with zero missing-library warnings when installed standalone.
- **Validator `[RESEARCH]` & Zero-Summary Matching:** Updated `scripts/validate_artifacts.py` (and its bundled copy) to recognize `[RESEARCH: <url>]` inline citations and ignore zero-count summary phrases like `0 [RESEARCH]` or `0 [FIELD-EVIDENCE]` during count and URL checks.

## v0.2.1, 2026-12-08

Patch release hardening skill installation, FDE discovery flow, and build handoff clarity.

- **YAML Frontmatter & Distribution:** Quoted `description` in all six `SKILL.md` files for strict YAML compatibility (`npx skills add`), added strict YAML validation in `tests/test_validate_artifacts.py`, bundled `scripts/validate_artifacts.py` inside `skills/product-ux-discovery/scripts/` with an automated sync test, and documented the `git clone` fallback in `README.md`.
- **FDE Discovery Flow:** Added multi-project `discovery/<project-slug>/` support, **Client Discovery Call Kit** & **Lean Unvalidated Mode** when Stage 1 ends `WEAK` with zero field evidence, proportional depth for low-risk tasks, single `main_action` narrowing before locking Stage 3, and Stage 2 refinements (`[RESEARCH]` optional without verifiable primary URL; no Stage 1 chronology repetition).
- **Hybrid Handoff & Gate Hygiene:** Added standalone `BUILD-RECOMMENDATION.md` template with **Builder Contract** (*Locked vs. Open Decisions*) and **Technical Bridge** (*Data, State, Integration Points*), stale `GAP` cleanup checks, `Audit History` in `05-ux-gate-report.md`, and non-bracket summary count rules in `dossier-rules.md`.
- **Legal & Docs Consistency:** Corrected copyright holder and author name to `Upiandi` in `LICENSE` and `docs/adr/`.

## v0.2.0, 2026-12-08

Pivot to integrated software and systems for Forward Deployed Engineers and AI Agents.

- **Vision & Scope Pivot (ADR-0010):** Retires the v1 solo-builder conversion-website constraint (superseding ADR-0004) and focuses the repository on **Forward Deployed Engineers and AI Agents** building **integrated software and system solutions**. Keeps one Primary User and one Primary Workflow as the Stage 2 psychology anchor while mapping surrounding System & Actor Handoffs, redefines `main_action` as Primary Workflow Action / Operational Outcome, and adds FDE system-context fields to the `Build Handoff Brief` in `00-index.md`.
- **Validated Methods:** Added **Service Blueprint** (Nielsen Norman Group / Shostack) to `references/validated-methods.md` and the Stage 1 and Stage 4 method excerpts (19 methods total).
- **Stage 4 Mandatory Edge Cases:** Updated the four mandatory edge cases in `04-journey-ia.md` and `scripts/validate_artifacts.py` to `Incomplete Input or Interrupted Workflow`, `Cost, Effort, or Switching Resistance`, `Trust or Data Accuracy Doubt`, and `Repeat User and Integration Failure Recovery`.
- **Validator, Tests, & CI:** Added `--allow-partial`, ISO `YYYY-MM-DD` date checks, `[RESEARCH]` URL enforcement, `00-index.md` Stage Status cross-checking, `methods_used` body checks, and error-level gate verdict enforcement in `scripts/validate_artifacts.py`. Added Python `unittest` suite in `tests/test_validate_artifacts.py` and GitHub Actions workflow in `.github/workflows/validate.yml`.
- **Standalone Packaging & Skill Quality:** Distributed `references/dossier-rules.md` to all five module skills with automated sync tests, tightened English-only skill `description` frontmatter for lower context overhead, and added host-compatibility checks.
- **Evals & Golden Examples:** Aligned `tests/evals.md` with integrated software/system scenarios and added two realistic fictional Golden Examples: `examples/warehouse-dispatch-sync/` (ERP-to-dispatch integration) and `examples/clinic-intake-billing-sync/` (EMR-to-billing intake bridge).

## v0.1.0, 2026-12-06

First release.

- Six skills: the `product-ux-discovery` orchestrator and the five modules `problem-framing-validation`, `user-psychology-mapping`, `business-ux-strategy`, `psych-driven-journey-ia`, and `pre-build-ux-gate`, each with its artifact template and its own excerpt of the methods library.
- The validated methods library at `references/validated-methods.md`: 18 methods across the five stages, each with its source, procedure, and limits. Sources are grouped in three unranked categories (research, research institution, expert practitioner), all equally acceptable to the gate.
- The Discovery Dossier format: six Markdown artifacts in a `discovery/` folder, with a shared frontmatter schema, fixed English section headings, and the four evidence labels `[USER-FACT]`, `[FIELD-EVIDENCE]`, `[RESEARCH]`, and `[HYPOTHESIS]`.
- The validator at `scripts/validate_artifacts.py`, Python 3 standard library only.
- The golden example at `examples/coffee-roastery/`: a complete dossier for a fictional roastery, ending in a PASS WITH RISKS gate verdict and a Build Handoff Brief.
- Evaluation prompts for all six skills and the first round of with-skill versus baseline results in `tests/`.
- Design decisions recorded in `GLOSSARY.md` and `docs/adr/`.
