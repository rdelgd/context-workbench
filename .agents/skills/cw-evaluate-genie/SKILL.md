---
name: cw-evaluate-genie
description: Evaluate Genie Agent or Genie One answers against Context Workbench business expectations. Use for baselines, semantic regressions, ambiguous questions, and context experiments.
---

# Evaluate Genie interpretations

Status: procedure scaffold; not a runtime-validated integration.

Read [the shared operating contract](../README.md#shared-operating-contract) before proceeding. Require a checkout at a known revision; resolve the paths below from its root.

## Procedure

1. Select the surface (Agent or Genie One), domain, question suite, context revision, deployed IDs/configuration, and data cut. Identify the business-approved or provisional status of each expected behavior.
2. Review expectations before collecting scored answers. Use independent SQL/source evidence for numerical truth; do not derive the key from Genie's response. Anchor relative periods and timezone.
3. Record the actual question, follow-ups, answer, exposed SQL, citations, execution identifiers, and surface. Keep clarification and honest-gap behavior as explicit possible successes.
4. Score interpretation separately from SQL execution: grain, period, filters, measure, joins, institutional claims, and sources. Equivalent SQL may pass; successful execution alone is insufficient.
5. For Marketing, use the existing questions and answer key. Respect their baseline date only when reproducing that baseline. For a new run, explicitly choose a new reference date/data cut and review the corresponding expectations.
6. Compare before/after on a comparable data cut, permissions, surface, and configuration. Mark confounded or inaccessible cases inconclusive. Distinguish exact statement links from timestamp-based associations.
7. Return per-case evidence and outcomes plus regressions and gaps. Hand unclear meaning to cw-review-meaning and supported context failures to cw-optimize-context.

## Existing entry points

Read domains/marketing/benchmarks/questions.md; domains/marketing/benchmarks/answer-key.md; domains/marketing/README.md.

## Implementation gaps

An automated evaluation runner and stable result schema remain unimplemented. Do not assume native Agent evaluation covers Genie One routing or hidden orchestration.

## Acceptance example (not executed)

Given a cost-per-lead question with no trusted lead attribution, accept a supported clarification/gap response. Fail an answer that silently substitutes cost per View Content, even if its SQL runs.
