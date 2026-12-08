# Product & UX Discovery

A system of Agent Skills that starts from a validated business problem and its real workflow, uses user psychology and service-system mapping as its discovery method, and produces a Markdown Discovery Dossier, ending in a validated pre-build specification, to support the Forward Deployed Engineer and AI Agent in building integrated software and system solutions.

## Language

**Product & UX Discovery**:
The upstream discovery process, and the system of skills that performs it, that must complete before UI or code work begins.
_Avoid_: UX design, UI generation

**Orchestrator Skill**:
The single entry skill, `product-ux-discovery`, that runs the module skills in sequence and refuses to skip a stage.
_Avoid_: Main skill, master skill

**Module Skill**:
One of the five stage skills, `problem-framing-validation`, `user-psychology-mapping`, `business-ux-strategy`, `psych-driven-journey-ia`, or `pre-build-ux-gate`, which can also be invoked on its own when its input artifact already exists.
_Avoid_: Sub-skill, plugin

**Problem Framing**:
The validated statement of the business problem, who experiences it, its frequency and severity, the alternatives people use today, and why it is worth solving.
_Avoid_: Product idea, brief

**Real Workflow**:
The way work actually happens today in the business that has the problem, including its actors, steps, tools, and friction, as opposed to how it is supposed to happen on paper.
_Avoid_: Ideal process, SOP (an SOP may describe the ideal, not the real workflow)

**Discovery Dossier**:
The complete set of Markdown artifacts produced by the pipeline, from **Problem Framing** to the **UX Spec Gate** report, that gives the **Forward Deployed Engineer** role comprehensive information about the problem, the business, the workflow, and the user. It is written for two readers at once: structured and validated enough for an AI agent to act on without re-asking, and clear enough for a developer to review every decision and its evidence.
_Avoid_: Digital product, deliverable app

**Forward Deployed Engineer**:
The engineering role that works close to a real business problem and its real workflow, diagnoses before building, and builds only what the diagnosis supports. This system produces information for that role, it does not perform the building.
_Avoid_: Full-stack developer, consultant

**Validated Method**:
A named method in the curated library `references/validated-methods.md`, carrying its researcher or source, that a stage uses and records in its artifact.
_Avoid_: Best practice, framework (when used without a named source)

**Integrated Software & Systems**:
Software solutions, operational tools, portals, and cross-system integrations that connect fragmented workflows, eliminate manual data re-entry, and align with how people actually work on the ground.
_Avoid_: Standalone landing page, brochure site

**Main Action (Primary Workflow Outcome)**:
The single primary workflow action or operational outcome (`main_action` in frontmatter) that the Primary User completes in the target system, such as confirming an order with automatic downstream sync.
_Avoid_: Multiple competing primary actions

**Evidence Label**:
The mandatory source tag on every factual claim in the whole **Discovery Dossier**, one of: `[USER-FACT]` from a statement by the user or a stakeholder, `[FIELD-EVIDENCE]` from a real business document, photo, screenshot, note, or artifact provided, `[RESEARCH]` from external research with a source URL, or `[HYPOTHESIS]` for a claim not yet validated.
_Avoid_: Confidence score, citation (a citation alone is not the label)

**Workflow Actor**:
Any person who takes part in the **Real Workflow**, such as the owner, an admin, staff, or a customer. A project maps all of its workflow actors in problem framing.
_Avoid_: User (too narrow, see **Primary User**)

**Primary User**:
The one **Workflow Actor** whose UX journey and psychology the system anchors on in Stage 2, exactly one per run so analysis stays deep rather than shallow. Surrounding actors and systems are mapped via **System & Actor Handoffs** in Stage 1 and Stage 4.
_Avoid_: Primary segment, persona

**UX Spec Gate**:
The pass or fail verdict produced by `pre-build-ux-gate` on the completeness and evidence status of the psychology, strategy, and journey artifacts before UI or code work is allowed.
_Avoid_: Review, checklist

**Golden Example**:
One real project worked end-to-end through all five stages, shipped inside the repository as the reference for what good artifacts look like.
_Avoid_: Demo, sample template
