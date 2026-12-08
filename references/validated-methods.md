# Validated Methods Library

Status: APPROVED. Reviewed and approved by the maintainer on 2026-12-06, with the source categories in their unranked form (ADR-0009). No method may be cited by any skill in this repository unless it appears in this library.

## Purpose

Every stage of the Product & UX Discovery pipeline must work from a named method in this library. A method is a named way of working, with a clear procedure and a source that can be checked, published or validated by a recognised researcher, an authoritative research institution, or an expert practitioner whose book is widely used as a reference. Tips, habits, and unsourced claims about best practice are not methods and never enter this library.

## Source categories

Only three categories of source are accepted, as decided during the design of this repository:

- **Research:** a peer-reviewed paper, journal article, or academic book by a recognised researcher in the field.
- **Research institution:** published research or method guidance from an authoritative UX research institution, such as Nielsen Norman Group or the Baymard Institute.
- **Expert practitioner:** a book by a practitioner that is widely cited and used as a reference in product or UX work.

The categories are not ranked, and the category recorded for a method is not a quality score. All three categories are equally acceptable as a gate criterion, because they answer different questions. The research category is the strongest ground for factual claims about human behaviour, since its claims were tested by other researchers before they were trusted. The expert practitioner category is often the canonical ground for procedural know-how, how to interview, how to position, how to frame risks, because that knowledge lives in field practice and its books, not in journals. A method is judged by whether its source is verifiable and whether it fits the job it is used for, never by its category alone.

Blog posts without a named accountable author, anonymous content, and social media posts are not accepted in any category.

## How a skill uses this library

1. Pick one to three methods from the stage list that fit the case at hand. More is not better; a method that does not change a question, a decision, or a check does not belong in the artifact.
2. Record in the artifact's Methods Used section: the method name exactly as written here, its source, and one or two sentences on why it fits this case.
3. Follow the method's procedure while producing the artifact, and label every factual claim with an evidence label as required by the pipeline rules.
4. The gate stage checks that every method named in an artifact exists in this library. A method name that is not in this library is a blocking issue.

## How a method enters this library

A new entry needs: the method name, the source with author and year, its category, the stage that uses it, a short procedure, what must be recorded in the artifact, and its limits. The maintainer reviews and approves the entry before any skill may cite it. Entries are removed or corrected when their source is shown to be wrong, superseded, or misrepresented.

---

## Stage 1: Problem Framing and Validation

Skill: `problem-framing-validation`. Artifact: `01-problem-framing.md`.

### The Mom Test

- **Source:** Rob Fitzpatrick, *The Mom Test*, 2013. Expert practitioner.
- **Use when:** interviewing the business owner, staff, or customers about the problem, especially when answers sound positive but vague.
- **Procedure:** Ask about past behaviour, not future intentions ("walk me through the last time this happened", never "would you use a tool that..."). Ask for concrete examples, numbers, and artifacts. Treat compliments and feature wishes as noise; treat stories, costs, and workarounds as signal. Never pitch a solution during the interview.
- **Record in artifact:** the concrete past examples and costs the interview produced, labelled `[USER-FACT]` or `[FIELD-EVIDENCE]`.
- **Limits:** The method improves interview honesty; it does not by itself prove a problem is worth solving. Pair it with the validation verdict in the artifact.

### Five Whys

- **Source:** Taiichi Ohno, *Toyota Production System: Beyond Large-Scale Production*, 1988, describing the practice from the Toyota Production System. Expert practitioner, with roots in industrial engineering research.
- **Use when:** a symptom is visible in the real workflow, such as orders getting lost, and the root cause is not yet clear.
- **Procedure:** State the symptom as one factual sentence. Ask why it happened, answer only with evidence, and repeat on each answer, usually four to six times, until the answer names a process, a missing tool, or a decision, rather than a person's carelessness. Stop when the cause is something the business could actually change.
- **Record in artifact:** the full why-chain in the Real Workflow Map section, with the root cause marked.
- **Limits:** One chain can hide branching causes. When evidence points in two directions, run two chains instead of forcing one.

### Jobs To Be Done, problem side

- **Source:** Clayton M. Christensen, Taddy Hall, Karen Dillon, and David S. Duncan, *Competing Against Luck*, 2016. Expert practitioner.
- **Use when:** framing what progress the person experiencing the problem is trying to make, and what they currently "hire" to do that job, including spreadsheets, chat messages, memory, or another person.
- **Procedure:** Write the job as a situation, a motivation, and an expected outcome, without naming any product. List everything currently hired for the job, including non-product workarounds. Note the anxieties and habits that keep the current hire in place.
- **Record in artifact:** the job statement and the current alternatives in the Current Alternatives and Their Costs section.
- **Limits:** A job statement is a framing, not evidence. The costs and frequency still need `[USER-FACT]` or `[FIELD-EVIDENCE]` support.

### Opportunity Solution Tree, problem space only

- **Source:** Teresa Torres, *Continuous Discovery Habits*, 2021. Expert practitioner.
- **Use when:** the problem interview produced several distinct problems and the pipeline must choose which one this project addresses.
- **Procedure:** Write the desired business outcome at the top. List the opportunities, meaning unmet needs and pain points from the evidence, under it. Pick exactly one opportunity for this project and write the rest down as out of scope. Solution ideas are not drawn in this stage.
- **Record in artifact:** the chosen opportunity as the Problem Statement, and the rejected opportunities in Open Risks or Anti-Scope notes for the strategy stage.
- **Limits:** Only the problem half of the tree belongs to this repository's stage 1. Drawing solutions here would skip the psychology and strategy stages.

### Service Blueprint

- **Source:** Nielsen Norman Group, Sarah Gibbons, "Service Blueprints: Definition", 2017, building on G. Lynn Shostack, *Harvard Business Review*, 1984. Research institution.
- **Use when:** mapping how frontstage user actions connect to backstage staff actions, existing tools, databases, APIs, and manual handoffs in an integrated system (used in Stage 1 for current-state diagnosis and Stage 4 for target-state handoffs).
- **Procedure:** Along the primary workflow steps, trace four layers: customer/user actions, frontstage actor or interface interactions, backstage actor actions, and supporting systems, tools, or data stores. Mark the line of interaction, line of visibility, and every manual re-entry or broken handoff between layers.
- **Record in artifact:** the frontstage-to-backstage-to-system handoffs and broken links in `01-problem-framing.md` (Real Workflow Map) or `04-journey-ia.md` (Primary Journey and Information Architecture).
- **Limits:** A service blueprint maps operational and system handoffs; it does not replace Stage 2 user psychology or Stage 5 usability inspection.

---

## Stage 2: User Psychology Mapping

Skill: `user-psychology-mapping`. Artifact: `02-user-psychology.md`.

### Fogg Behavior Model

- **Source:** B.J. Fogg, Stanford University, behaviormodel.org, and *Tiny Habits*, 2020. Research and expert practitioner.
- **Use when:** explaining why the Primary User does or does not perform the behaviour the business needs, such as placing an order, completing a form, or returning.
- **Procedure:** For the target behaviour, assess three elements: motivation, ability (how easy the behaviour is, across time, money, effort, and routine), and prompt (whether anything reminds or triggers the user at the right moment). A behaviour fails when any one of the three is missing, so name the missing element rather than blaming motivation by default.
- **Record in artifact:** the three elements and the missing one, in the Motivations and Cognitive Friction sections.
- **Limits:** The model explains single behaviours well. It does not replace the mental model work below for how the user understands the system.

### Cognitive Load Theory

- **Source:** John Sweller, "Cognitive Load During Problem Solving: Effects on Learning", *Cognitive Science*, 1988. Research.
- **Use when:** mapping friction in the real workflow, especially steps where the user must remember, calculate, compare, or re-enter information.
- **Procedure:** Walk the real workflow step by step. At each step, list what the user must hold in memory, work out, or look up that is not the actual goal of the step. Mark steps where information needed later is only available earlier, or only in someone's head. These are the friction points the UX must remove or carry for the user.
- **Record in artifact:** the friction points, step by step, in the Cognitive Friction in the Real Workflow section.
- **Limits:** The theory comes from learning research. Use it here to find memory and effort burdens in a workflow, not to score or grade users.

### Mental Models and Conceptual Models

- **Source:** Don Norman, *The Design of Everyday Things*, 1988, revised edition 2013. Expert practitioner, with roots in cognitive psychology research.
- **Use when:** describing how the Primary User currently believes the business, the offer, or the process works, and where that belief differs from how it actually works.
- **Procedure:** Write the user's believed model in their own terms, from interview language. Write the actual model beside it. List every gap between the two, because each gap is a place where the UX must teach, signal, or redesign, rather than a place where the user is wrong.
- **Record in artifact:** the believed model, the actual model, and the gaps, in the Mental Model section.
- **Limits:** A believed model can only come from the user's own words or observed behaviour. An agent guessing at a mental model must label it `[HYPOTHESIS]`.

### Principles of Persuasion, for trust and doubt only

- **Source:** Robert B. Cialdini, *Influence: The Psychology of Persuasion*, 1984, revised edition 2021. Research and expert practitioner.
- **Use when:** mapping what makes the Primary User trust or doubt the business, such as social proof, authority, consistency, and scarcity.
- **Procedure:** For each doubt found in the evidence, name the principle that honestly answers it and the real proof the business has. If the business has no real proof for a doubt, record the doubt as an open risk.
- **Record in artifact:** doubts, the principle, and the real proof, or the open risk, in the Doubts and Trust Triggers section.
- **Limits, hard rule:** This method is used to understand trust, never to manufacture it. Invented testimonials, invented numbers, and false scarcity are fabrication, and the pipeline forbids them everywhere.

---

## Stage 3: Business and UX Strategy

Skill: `business-ux-strategy`. Artifact: `03-business-ux-strategy.md`.

### Positioning

- **Source:** April Dunford, *Obviously Awesome*, 2019. Expert practitioner.
- **Use when:** producing the value proposition options and the differentiation the user must choose between.
- **Procedure:** Work through five components in order: the alternatives the customer would use if this offer did not exist, the unique attributes of this offer, the value those attributes enable, the customers who care most about that value, and the market category that makes the value obvious. Value propositions are then written from these components, not invented as slogans.
- **Record in artifact:** the five components, then two to three value proposition options derived from them, in the Value Proposition and Differentiation sections.
- **Limits:** Positioning describes how an offer is framed against real alternatives. It cannot rescue an offer whose problem failed validation in stage 1.

### Value Proposition Canvas

- **Source:** Alexander Osterwalder, Yves Pigneur, Greg Bernarda, and Alan Smith, *Value Proposition Design*, Strategyzer, 2014. Expert practitioner.
- **Use when:** checking that the chosen value proposition actually answers the psychology mapped in stage 2.
- **Procedure:** On the customer side, list the Primary User's jobs, pains, and gains, taken from artifacts 01 and 02, not invented here. On the offer side, list what the offer provides, how it relieves each pain, and how it creates each gain. Every pain from stage 2 must either be relieved or be named as knowingly unaddressed.
- **Record in artifact:** the two sides and the fit between them, as the justification under the chosen value proposition.
- **Limits:** A filled canvas shows fit on paper. It is not market validation, and unvalidated entries keep their `[HYPOTHESIS]` labels.

### The Four Product Risks, strategy check

- **Source:** Marty Cagan, *Inspired*, 2017, building on his Silicon Valley Product Group writing. Expert practitioner.
- **Use when:** stress-testing the strategy before the journey is designed, and again as input to the gate.
- **Procedure:** Ask four questions of the strategy: value (will the Primary User choose this), usability (can they work out how to get the value), feasibility (can it be built with what the builder has), and viability (does it work for the business, including cost, price, and rules). Record the riskiest answer honestly; the strategy stage may not silently assume all four are fine.
- **Record in artifact:** the four answers in the Hypothesis Risks section, each with its evidence label.
- **Limits:** This is a risk checklist, not a scoring system. Do not turn it into numbers that pretend to be measurement.

---

## Stage 4: Journey and Information Architecture

Skill: `psych-driven-journey-ia`. Artifact: `04-journey-ia.md`.

### Information Architecture

- **Source:** Peter Morville and Louis Rosenfeld, *Information Architecture for the World Wide Web*, 1998, 4th edition as *Information Architecture: For the Web and Beyond*, 2015. Expert practitioner, with research institution support from Nielsen Norman Group guidance.
- **Use when:** designing the structure, grouping, and labelling of the website's information.
- **Procedure:** Design four systems deliberately: organisation (how content is grouped, following the Primary User's mental model from stage 2, not the business's internal structure), labelling (words the user themselves used in interviews), navigation (how the user moves and always knows where they are), and search (only if the content volume genuinely needs it). Every main section of the site must trace back to a journey step.
- **Record in artifact:** the four decisions in the Information Architecture section, with labelling choices quoted from user language where available.
- **Limits:** An architecture derived from an unvalidated mental model inherits that risk; the label travels with it.

### Journey Mapping

- **Source:** Nielsen Norman Group, including Kate Kaplan, "When and How to Create Customer Journey Maps", 2016. Research institution.
- **Use when:** building the primary journey from first contact to the main action.
- **Procedure:** Fix one persona, here the Primary User, and one scenario with a clear goal. Lay out the phases the user actually passes through. For each step record the user's action, their thought or doubt, and the evidence or content that answers it. Mark the moments of highest doubt explicitly, because the design effort belongs there.
- **Record in artifact:** the journey table required by the template, with doubt and proof in every row. A row without proof is marked as a gap.
- **Limits:** A journey map is a model built from the evidence in artifacts 01 and 02. Steps with no evidence behind them are labelled `[HYPOTHESIS]`, not drawn as fact.

### Hick's Law

- **Source:** W.E. Hick, "On the Rate of Gain of Information", *Quarterly Journal of Experimental Psychology*, 1952, and R. Hyman, 1953. Research.
- **Use when:** deciding how many choices a journey step, menu, catalogue, or form may present at once.
- **Procedure:** Count the meaningful choices at each step. Where the count is high and the choices are hard to tell apart, group them, order them by what the Primary User most often wants, or split the decision across steps. Never reduce choices by hiding the one the user actually came for.
- **Record in artifact:** any step where choices were grouped or split, with the reason, in the journey table notes or the Information Architecture section.
- **Limits:** The law concerns decision time, not decision quality. Fewer choices is not automatically better; the goal is choices the user can tell apart.

### Card Sorting, IA validation option

- **Source:** Donna Spencer, *Card Sorting: Designing Usable Categories*, 2009, with method guidance from Nielsen Norman Group. Expert practitioner and research institution.
- **Use when:** the information architecture is contested or the business's grouping and the users' grouping disagree, and real users are available to test with.
- **Procedure:** Give participants the content items as cards and ask them to group and name the groups in their own words, without showing them the proposed structure first. Compare the groupings across participants and revise the architecture where users consistently agree with each other and disagree with the proposal.
- **Record in artifact:** that card sorting was run, with how many participants, and what it changed, or that it was recommended but not run, as an open risk.
- **Limits:** This method needs real participants. An agent may recommend it and record it as an open risk, but may never simulate or fabricate its results.

Note: **Service Blueprint** (defined under Stage 1 above) may also be used in Stage 4 to trace how each journey step connects to backstage actors, supporting tools, and system integrations.

---

## Stage 5: Pre-Build UX Gate

Skill: `pre-build-ux-gate`. Artifact: `05-ux-gate-report.md`.

### Heuristic Evaluation

- **Source:** Jakob Nielsen, 1994, and the 10 Usability Heuristics, Nielsen Norman Group. Research institution, with research roots in Nielsen and Molich, 1990.
- **Use when:** the gate reviews the UX specification in artifact 04 for known usability failures before any build is allowed.
- **Procedure:** Check the specification against the ten heuristics, including visibility of system status, match with the real world and the user's language, user control, consistency, error prevention, recognition over recall, and helping users recover from errors. For each failure found, name the heuristic, the place in the specification, and the journey step it would harm.
- **Record in artifact:** every failure as a checklist item in the gate report, marked blocking or non-blocking with a reason.
- **Limits:** Heuristics catch known classes of failure. Passing them does not prove the design will work; that is why the gate also audits evidence and methods.

### Cognitive Walkthrough

- **Source:** Cathleen Wharton, John Rieman, Clayton Lewis, and Peter Polson, "The Cognitive Walkthrough Method: A Practitioner's Guide", in *Usability Inspection Methods*, 1994. Research.
- **Use when:** the gate tests whether a first-time Primary User could complete the main action using only what the specification gives them.
- **Procedure:** Take the primary journey step by step, as a new user with the goal from stage 3 and the mental model from stage 2. At each step ask: will the user try to do the right thing, will they notice the correct action is available, will they connect the action with their goal, and will they see that they are making progress. A no at any step is a finding.
- **Record in artifact:** the walkthrough result per journey step, with findings listed as blocking issues or open risks.
- **Limits:** The walkthrough is only as honest as the mental model it uses. If that model is labelled `[HYPOTHESIS]`, the walkthrough result inherits the label.

### Baymard Institute Research Guidelines

- **Source:** Baymard Institute, large-scale usability research programme on e-commerce user experience, ongoing. Research institution.
- **Use when:** the project is a conversion website with catalogue, cart, form, or checkout-like flows, and the gate needs evidence-based checks for those flows.
- **Procedure:** Check the specification against the Baymard guideline areas that apply to the flows in artifact 04, such as product listing, filtering, product pages, and form behaviour. Cite the guideline area used for each check. Skip areas that do not apply rather than forcing them.
- **Record in artifact:** the guideline areas checked and the findings, in the Method Audit section of the gate report.
- **Limits:** Baymard research covers e-commerce interfaces. For non-commerce conversion sites, use only the areas that genuinely transfer, and say so.

---

## Methods deliberately not included

- Generic design thinking workshops: too broad to be one procedure, and their useful parts are covered here by named, checkable methods.
- Any persuasion technique that depends on deception, invented proof, or pressure the user cannot see. These conflict with this repository's evidence rules and are excluded by design, not by oversight.
- Aesthetic and visual design methods: this repository ends at a validated UX specification. Visual design belongs to downstream skills that consume the dossier.
