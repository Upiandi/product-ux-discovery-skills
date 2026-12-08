# Pivot to integrated software and systems for Forward Deployed Engineers and AI Agents

Status: Accepted on 2026-12-08. Supersedes [ADR-0004](0004-v1-scope-solo-builders-conversion-websites.md) and updates the tagline in [ADR-0008](0008-keep-the-repository-name-change-the-tagline.md).

## Context

In practice, Forward Deployed Engineers (FDEs) rarely build standalone conversion websites. They embed with clients to diagnose fragmented operational workflows, manual data re-entry across disconnected tools, and human adoption bottlenecks, then build integrated software and system solutions. Restricting the repository to conversion websites created a mismatch between the intended beneficiary (ADR-0006) and the actual problem domain.

## Decision

1. **Target audience:** The repository specifically serves **Forward Deployed Engineers and AI Agents** working together, retiring the solo-builder conversion-website scope.
2. **Domain:** Full pivot to **integrated software and system solutions** (internal tools, operational portals, workflow automation, and cross-system integrations).
3. **End boundary:** The pipeline still stops at a validated **Discovery Dossier** and **Build Handoff Brief** before any UI or code is built (preserving ADR-0006). The brief now carries explicit system integration context: existing systems and integration points, manual re-entry eliminated, and operational/failure constraints.
4. **Depth over breadth:** Each discovery run still anchors Stage 2 psychology on **one Primary User** and **one Primary Workflow** so the analysis stays deep rather than shallow, while Stage 1 and Stage 4 explicitly map **System and Actor Handoffs** across surrounding actors and tools.
5. **Schema compatibility:** The frontmatter field `main_action` is retained for schema stability and redefined as the **Primary Workflow Action / Operational Outcome**. Stage 4's four mandatory edge cases are updated to system-relevant failure and adoption scenarios: `Incomplete Input or Interrupted Workflow`, `Cost, Effort, or Switching Resistance`, `Trust or Data Accuracy Doubt`, and `Repeat User and Integration Failure Recovery`.
