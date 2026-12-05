---
stage: 2
skill: user-psychology-mapping
status: in-review
created: 2026-12-06
updated: 2026-12-06
primary_user: "Busy office worker who orders a laundry pickup weekly"
main_action: "Order a laundry pickup via Instagram DM"
methods_used:
  - Fogg Behavior Model
  - Cognitive Load Theory
  - Mental Models and Conceptual Models
  - Principles of Persuasion, for trust and doubt only
evidence_counts:
  user_fact: 15
  field_evidence: 6
  research: 1
  hypothesis: 10
---

# User Psychology

<!--
This profile is built only from the stage 1 problem framing supplied for
this run (verdict VALID) plus clearly labelled hypotheses. No direct
interview with the Primary User and no external research were available in
this run, so no claim below is labelled [RESEARCH], and every inferred
psychological claim is labelled [HYPOTHESIS].
-->

## Primary User

The Primary User is the busy office worker who orders a laundry pickup weekly. [USER-FACT] She is the actor whose behaviour the business needs, placing the pickup order, and she is the one who experiences the friction in the validated problem: she re-sends her address every time she orders and waits hours for a reply confirming the pickup. [USER-FACT] The service-side actors, the people answering the Instagram DMs and the drivers who work from the chat threads, are Workflow Actors from artifact 01; their friction shapes her experience, but they receive no profile of their own in this stage. [FIELD-EVIDENCE] The scale of what she is exposed to is not trivial: about 10 of roughly 120 monthly pickups are missed or misaddressed. [FIELD-EVIDENCE]

## Mental Model

How she appears to believe the process works, stated as inference rather than as her own words, because no interview with her was available in this run: sending the DM is the order, the address she types is the address the driver will use, and a confirmation reply will close the loop. [HYPOTHESIS]

How it actually works: her order is one message inside an Instagram DM thread, and drivers work directly from those chat threads, so the order and the address exist only as chat text that a human has to notice, read, and act on. [FIELD-EVIDENCE] Confirmation depends on someone on the service side replying, which in practice takes hours. [USER-FACT]

The gaps between the two models:

- Gap 1, the address as a record: she supplies her address fresh in every order, so there is no standing address record for either side to rely on; each order re-creates it and can re-create it wrong. [USER-FACT]
- Gap 2, confirmation as closure: she treats the confirmation reply as the moment the pickup becomes real, but that reply arrives hours after she sends the order, so for hours she cannot tell whether the pickup exists at all. [USER-FACT]
- Gap 3, the thread as a system: she likely experiences the DM thread as talking to the service as a single party, while in reality the thread is also the drivers' working document, a hand-off she cannot see. [HYPOTHESIS]

## Motivations

The progress she is trying to make, inferred from her behaviour: keep her work clothes cycling through laundry without spending her own time and attention on the logistics, since she orders on a weekly rhythm rather than occasionally. [HYPOTHESIS] Her weekly ordering itself is the given behaviour. [USER-FACT]

Assessed with the Fogg Behavior Model for the behaviour "order this week's pickup":

- **Motivation:** present and recurring; a weekly order pattern means the need returns on a schedule and she keeps coming back to this service to meet it. [USER-FACT]
- **Ability:** reduced by the process, not by her. Every order requires her to compose the request in chat and re-send her full address, and then to wait hours before she knows whether anything was booked. [USER-FACT]
- **Prompt:** she supplies her own prompt today, remembering to order each week; the service side provides no timely prompt of its own, and its confirmation, the signal that would close the behaviour, arrives hours late. [HYPOTHESIS]

The behaviour does not fail on motivation. It is taxed on ability, and the missing element on the service side is a prompt and confirmation that arrive when the behaviour happens, not hours later. [HYPOTHESIS]

## Pain Points

In the order she feels them:

- Having to re-send her address with every single order, for a service she uses every week. [USER-FACT]
- Waiting hours for a reply confirming the pickup, not knowing in the meantime whether the pickup is booked. [USER-FACT]
- The standing risk behind both of the above: that her pickup is one of the roughly 10 in 120 each month that are missed or sent to the wrong address. [FIELD-EVIDENCE]

## Cognitive Friction in the Real Workflow

Walking the workflow from artifact 01, with the load marked at each step:

- Step 1, composing the order in the DM: she must recall and re-enter information the service has received from her many times before, above all her own address, which is effort that is not the goal of the step. [USER-FACT]
- Step 2, waiting for confirmation: she must hold an open question in memory for hours, whether the pickup is booked, and decide herself when to check the thread or chase it. [USER-FACT]
- Step 3, the pickup itself: because drivers work from the chat threads, the address she typed in step 1 is the only version of it that exists, so any slip she made while re-typing it under time pressure travels unchanged to the driver. [FIELD-EVIDENCE]
- Step 4, the following week: nothing from the previous order carries forward for her; the remembering and re-entering start again from zero. [USER-FACT]

## Doubts and Trust Triggers

- Doubt: "Has my pickup actually been booked?" The honest answer available to this business today is its own confirmation reply, a written commitment in the same thread she ordered in, which fits Cialdini's commitment and consistency principle; the problem is timing, not existence, because the reply takes hours to arrive. [USER-FACT]
- Doubt: "Will the driver come to the right address?" The only proof the business currently produces is the address text sitting in the chat thread itself, which is also the mechanism behind the misaddressed pickups, so this doubt has no strong real proof behind it today and is recorded as an open risk below. [FIELD-EVIDENCE]
- Doubt: "Is this service reliable enough for clothes I need for work?" No real proof for this doubt exists in the material supplied for this run, such as a completed-pickup record she can see or permissioned feedback from other customers, so no proof is claimed here and the doubt is carried into Open Risks rather than answered with invented social proof. [HYPOTHESIS]

## Decision Triggers

- The weekly rhythm itself: her need recurs every week, so the recurring moment when her work clothes need washing is the trigger that starts each order. [USER-FACT]
- The likely immediate prompt is running low on clean work clothes for the days ahead, which would explain the weekly regularity, but the exact moment and wording of that trigger were not observed and stay an inference. [HYPOTHESIS]
- A fast, explicit confirmation would act as the closing trigger that tells her the behaviour is complete for this week; today that signal arrives hours late, which is why the chase and the uncertainty sit inside the trigger rather than after it. [HYPOTHESIS]

## Methods Used

- Fogg Behavior Model (B.J. Fogg, Stanford University, behaviormodel.org, and *Tiny Habits*, 2020): used to assess motivation, ability, and prompt for the weekly ordering behaviour, and to name ability and the late service-side prompt, rather than motivation, as the weak elements.
- Cognitive Load Theory (John Sweller, "Cognitive Load During Problem Solving: Effects on Learning", *Cognitive Science*, 1988): used to walk the real workflow and mark what she must remember, re-enter, and hold open at each step.
- Mental Models and Conceptual Models (Don Norman, *The Design of Everyday Things*, 1988, revised 2013): used to set her believed model of ordering beside the actual chat-thread model and to list the three gaps the UX must close.
- Principles of Persuasion, for trust and doubt only (Robert B. Cialdini, *Influence*, 1984, revised 2021): used only to match each doubt to proof the business actually has, and to refuse proof it does not have.

## Open Risks

- Her mental model, her motivations beyond the weekly pattern, and her decision trigger are inferred from the stage 1 material, not from an interview with her; every such claim above is labelled [HYPOTHESIS] and this profile should be treated as unvalidated on those points until a buyer interview confirms them.
- No external research was available in this run, so the profile contains no [RESEARCH] claims and no audience or competitor comparison; stage 3 must not treat the absence of research as evidence that none is needed.
- The doubt about the driver reaching the right address has no strong real proof behind it in the current process, and the reliability doubt has none at all; the strategy and journey stages must either design real proof for these doubts or carry them as risks, and must not paper over them with testimonials or claims this business has not earned.
- The confirmation delay is described in the given material only as "hours"; how long it typically is, and at what point in that wait she gives up or chases, is unknown and is a first question for the interview that should follow this stage. [HYPOTHESIS]
