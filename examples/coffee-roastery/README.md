# Golden Example: Coffee Roastery Wholesale Ordering

This example is a complete Discovery Dossier produced by running all five stages of the pipeline on one case, in order, with no stage skipped. It is the reference for what good artifacts look like in this repository.

The business, Kopi Kala Roastery, is fictional, and so are its people and its numbers. It was written as a realistic scenario for a small roastery whose wholesale orders arrive through WhatsApp chat. Inside the dossier, the evidence labels show how each claim would be sourced in a real engagement: statements the owner made in interview are `[USER-FACT]`, material she showed from her chats and notes is `[FIELD-EVIDENCE]`, and anything the discovery could not confirm is kept as `[HYPOTHESIS]`.

Read the dossier in order:

1. `discovery/01-problem-framing.md`
2. `discovery/02-user-psychology.md`
3. `discovery/03-business-ux-strategy.md`
4. `discovery/04-journey-ia.md`
5. `discovery/05-ux-gate-report.md`
6. `discovery/00-index.md`, the summary and the Build Handoff Brief

The dossier passes the repository validator with no errors:

```bash
python3 scripts/validate_artifacts.py examples/coffee-roastery/discovery
```
