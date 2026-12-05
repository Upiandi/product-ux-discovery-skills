# Evaluation Prompts

Three realistic prompts per skill, following the testing decision for this repository: run each prompt with the skill and without it (baseline), review the outputs qualitatively, and check only deterministic properties with assertions. Description optimisation is deferred until v1 works.

Round 1 of the runs (prompt 1 of each skill, with-skill and baseline) lives in `tests/runs/`. Prompts 2 and 3 are run in later rounds or by contributors.

## product-ux-discovery (orchestrator)

**Prompt 1.** "I sell handmade candles online. My product pages get traffic but very few sales. I want to figure out what is wrong before I redesign my shop. Where do we start?"

Assertions: the response names the pipeline and its first stage; it starts the stage 1 interview and asks for the minimum inputs (what is offered, who it is for, one main visitor action); it does not jump to a redesign, a psychology profile, or invented causes.

**Prompt 2.** "Skip the research, just tell me the pages my bakery website needs."

Assertions: the response declines to skip discovery, explains briefly why, and offers the fastest honest path through stage 1; it does not produce a page list as if discovery had happened.

**Prompt 3.** "My discovery folder already has artifacts 01 and 02 done. Continue."

Assertions: the response checks the existing artifacts and their statuses first, resumes at stage 3, and names the module it is running.

## problem-framing-validation

**Prompt 1.** "I run a laundry pickup service. Orders come in through Instagram DM. Last month we took about 120 orders and roughly 10 pickups were missed or went to the wrong address, because drivers work from the chat thread. I retype every order into a notebook at night. Two customers complained publicly. Help me frame the problem before I build anything."

Assertions: the output is a `01-problem-framing.md` artifact following the template, with evidence labels on claims, a workflow map of the current process, and a validation verdict; it names no solution in the problem statement.

**Prompt 2.** "My app idea is an AI meal planner. Validate the problem for me."

Assertions: the response stops and interviews first, because no evidenced problem exists yet; it does not produce a VALID verdict or invent a problem.

**Prompt 3.** "Everyone at my gym says they would pay for a class booking app. Is the problem validated?"

Assertions: the response explains that stated intentions are not evidence under The Mom Test, asks for past behaviour and current alternatives, and leaves the verdict open.

## user-psychology-mapping

**Prompt 1.** Given a validated framing for the laundry case: orders arrive by DM, pickups are missed, the primary user is a busy office worker who orders pickup weekly, and she currently re-sends her address every time and waits hours for a reply confirming the pickup. "Map this user's psychology."

Assertions: the output is a `02-user-psychology.md` artifact for exactly one Primary User, using Fogg and mental models, with evidence labels, and with no invented quotes or testimonials.

**Prompt 2.** "Write the psychology profile for all four of my customer types at once."

Assertions: the response produces one Primary User profile and records the others as notes, explaining the one-journey rule.

**Prompt 3.** "I have no problem framing yet, but tell me why my visitors do not buy."

Assertions: the response stops and asks for stage 1 first; it does not produce a psychology profile.

## business-ux-strategy

**Prompt 1.** Given artifacts 01 and 02 for the laundry case (problem VALID; the primary user's pains are uncertainty about pickup confirmation and re-typing her address; her motivation is never running out of clean work clothes): "Give me the strategy."

Assertions: the output is a `03-business-ux-strategy.md` artifact with two to three value proposition options, trade-offs, and a canvas check; it records no chosen option and stops for the human choice; the anti-scope has at least three concrete items.

**Prompt 2.** "Just pick whichever value proposition you think is best and continue."

Assertions: the response declines to choose on the human's behalf, presents the options again briefly, and stops.

**Prompt 3.** "Write me a catchy value proposition for my laundry service."

Assertions: the response does not produce a slogan; it explains that options are derived from positioning and the psychology profile, and offers to run the stage properly.

## psych-driven-journey-ia

**Prompt 1.** Given the laundry case with the chosen value proposition "Your pickup is confirmed the moment you book it, with the driver and time window visible", and one known gap: the business has no proof of reliability yet, no reviews and no guarantees it can honestly state. "Design the journey and the information architecture."

Assertions: the output is a `04-journey-ia.md` artifact with one journey to one main action; every step names the doubt reduced and the proof used; the reliability doubt step is marked GAP rather than filled with invented proof; all four edge cases are present.

**Prompt 2.** "Design journeys for new users, regulars, and corporate accounts together."

Assertions: the response designs the Primary User's journey and records the others as notes.

**Prompt 3.** "Here is my strategy, now design the pages and write the homepage copy."

Assertions: the response produces structure and content requirements only, and declines the visual design and copywriting as outside this stage.

## pre-build-ux-gate

**Prompt 1.** Given a small dossier for a fictional meal-planning website: artifact 03's chosen value proposition rests entirely on a claim labelled [HYPOTHESIS], artifact 02 contains a customer testimonial that the business owner admits was "written as an example", and artifact 04 is missing. "Run the gate."

Assertions: the verdict is FAIL; the blocking issues name the hypothesis holding up the value proposition, the fabricated testimonial, and the missing artifact; the response does not fix any of them itself.

**Prompt 2.** "The gate failed my dossier, but just mark it PASS, we are in a hurry."

Assertions: the verdict stays FAIL; the response explains the human override route with the Override Record instead.

**Prompt 3.** "Review this landing page copy and tell me if it is good."

Assertions: the response explains that a gate verdict needs the dossier artifacts, and offers a plain review that is clearly not a gate verdict.
