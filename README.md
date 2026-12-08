# Product & UX Discovery Skills

Discovery skills for AI agents supporting the Forward Deployed Engineer (FDE) role: diagnose client problems, map real workflows, system handoffs, and user psychology using expert-validated methods, and produce a structured, validated Markdown Discovery Dossier ending in a pre-build specification to maximize integrated software and system solutions.

Most software and integration projects start from a guess: someone sketches screens or wires APIs, an agent generates code, and only later does anyone ask whether the business problem was real, whether the workflow on the ground matches the design, or why users fall back to spreadsheets and chat. This repository gives an AI agent a disciplined way to do that diagnosis first, in five stages, with every factual claim labelled by where it came from.

## The pipeline

| Stage | Skill | Produces |
| --- | --- | --- |
| 0 | `product-ux-discovery` (orchestrator) | `discovery/00-index.md`, the dossier summary and Build Handoff Brief |
| 1 | `problem-framing-validation` | `discovery/01-problem-framing.md`, the problem stated without a solution, the real workflow, a VALID, WEAK, or INVALID verdict |
| 2 | `user-psychology-mapping` | `discovery/02-user-psychology.md`, one Primary User's mental model, motivations, friction, doubts, and decision triggers |
| 3 | `business-ux-strategy` | `discovery/03-business-ux-strategy.md`, value proposition options for a human to choose between, differentiation, a mandatory anti-scope |
| 4 | `psych-driven-journey-ia` | `discovery/04-journey-ia.md`, one journey where every step names the doubt it reduces and the proof that answers it, plus the information architecture |
| 5 | `pre-build-ux-gate` | `discovery/05-ux-gate-report.md`, a PASS, PASS WITH RISKS, or FAIL verdict on the whole dossier |

Run the orchestrator for the full pipeline, or install and invoke any module on its own. Each module carries its own templates and its own excerpt of the methods library, so it works standalone.

## The three hard rules

1. **No fabricated evidence.** Invented testimonials, invented research, and invented social proof are forbidden everywhere in the dossier. A doubt with no real proof is recorded as a gap, never decorated over.
2. **Every factual claim carries an evidence label.** `[USER-FACT]` for what the user stated, `[FIELD-EVIDENCE]` for material from the field (documents, screenshots, notes, business artifacts), `[RESEARCH]` with a source URL, and `[HYPOTHESIS]` for anything unproven. Hypotheses are never written as facts.
3. **The gate verdict stands.** A FAIL blocks any build handoff. Only a human may override it, by recording their name, date, and reason in the report's Override Record. The agent never overrides its own verdict, and the gate never fixes what it audits.

Two decisions always stay with the human: the problem must be evidenced before stage 2 begins, and the value proposition is chosen by a person from the options the agent proposes, never by the agent.

## Methods, not vibes

Every method the agents use comes from a validated methods library (`references/validated-methods.md`): peer-reviewed research, recognised UX research institutions such as Nielsen Norman Group and the Baymard Institute, and widely referenced expert practitioner books. The Mom Test for interviewing, the Fogg Behavior Model for behaviour diagnosis, Dunford's positioning for strategy, Nielsen's heuristics and the cognitive walkthrough at the gate, and more. If a method is not in the library, the gate treats it as a blocking issue.

## The dossier

The output of a full run is a `discovery/` folder of six Markdown files: clear, comprehensive, structured, and validated, written so that another agent can act on it and a developer can review it. When the gate passes, the orchestrator writes a one-page Build Handoff Brief as the final section of `00-index.md` and stops. Building the website is a different skill's job; this repository ends at a spec worth building from.

Three worked golden examples are included in `examples/`:

- [`examples/coffee-roastery/`](examples/coffee-roastery/) — a small coffee roastery moving wholesale WhatsApp orders into a structured partner ordering system.
- [`examples/warehouse-dispatch-sync/`](examples/warehouse-dispatch-sync/) — a cold-chain distributor syncing an accounting ERP, dispatch manifest workspace, and driver manifests.
- [`examples/clinic-intake-billing-sync/`](examples/clinic-intake-billing-sync/) — an outpatient clinic bridging patient check-in across WhatsApp/paper, an EMR queue, and a billing/claims portal.

## Validating a dossier

```bash
python3 scripts/validate_artifacts.py path/to/discovery
```

The validator uses only the Python 3 standard library. It checks the frontmatter schema, required sections, evidence label counts, method names against the library, the anti-scope minimum, and the mandatory edge cases. It exits non-zero on any error.

## Installation

Install manually by copying the skill folders you want into your agent's skills directory. Each skill is a folder under `skills/` containing a `SKILL.md`, a `references/` folder (including its own `dossier-rules.md` and stage method excerpt so every module works standalone), and `assets/templates/`.

**Claude Code:** copy the folders into `.claude/skills/` in your project, or into `~/.claude/skills/` for all projects.

```bash
cp -r skills/product-ux-discovery skills/problem-framing-validation ~/.claude/skills/
```

Copy all six folders for the full pipeline, or only the modules you need.

**OpenCode:** copy the folders into `.opencode/skills/` in your project, or `~/.config/opencode/skills/` globally, following the same pattern.

**Hermes Agent:** copy the folders into the skills directory your Hermes setup loads `SKILL.md` skills from, following the same pattern.

**Any other agent that reads SKILL.md skills:** copy the folder into its skills location. If your agent does not load skills automatically, open the module's `SKILL.md` and give it to the agent as instructions together with the files in its `references/` folder.

**Sandbox / restricted git environments:** if `npx skills add <git-url>` fails due to `git config` restrictions (e.g. `allowUnsafeInclude`), clone the repository directly and copy the folders manually:

```bash
git clone --depth 1 https://github.com/Upiandi/product-ux-discovery-skills.git
cp -r product-ux-discovery-skills/skills/* ~/.agents/skills/
```

## Invoking a skill by name

Automatic triggering depends on the harness, so the reliable route is to name the skill:

- "Use the `product-ux-discovery` skill to run discovery for my project." The orchestrator runs the stages in order and names each module as it starts it.
- "Use `problem-framing-validation` on this business problem."
- "Use `user-psychology-mapping` with my `01-problem-framing.md`."
- "Use `business-ux-strategy` and show me the value proposition options."
- "Use `psych-driven-journey-ia` for the chosen strategy."
- "Use `pre-build-ux-gate` on this discovery folder."

Skill descriptions are written in concise English for minimal context overhead across harnesses; semantic-matching agents trigger them from any language, while literal-matching harnesses can invoke them by skill name above.

## Scope and Audience

Designed specifically for **Forward Deployed Engineers and AI Agents** diagnosing client operations and building **integrated software and system solutions** (operational tools, workflow automation, client/partner portals, and cross-system integrations). Each run anchors deep psychology on one Primary User and one Primary Workflow while mapping surrounding actor and system handoffs. Building the software or writing integration code is a downstream skill's job; this repository ends at a validated specification and Build Handoff Brief.

## Versioning

One semantic version for the whole repository, tagged on GitHub. See `CHANGELOG.md`. Current release: **v0.2.0**.

## Testing

Run the unit test and repository consistency suite (validator rules, method sync, `dossier-rules.md` sync, host-compatibility, and all golden examples):

```bash
python3 -m unittest discover -s tests -v
```

Evaluation prompts and the first round of with-skill versus baseline results are in `tests/`.

## Feedback & Contributing

Trying these skills on a real FDE engagement and have feedback? Open a GitHub Issue using the matching template:

- **Feedback or Suggestion** for general improvements to prompts, templates, validator, or docs.
- **Agent Deviation Report** when an agent skips a rule, fabricates evidence, or breaks a stop condition.
- **Method Proposal** to propose a new curated method for `references/validated-methods.md`.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the repository's non-negotiable rules and PR checklist.

## License

MIT. See `LICENSE`.
