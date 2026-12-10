---
name: cw-review-meaning
description: Review a business definition or proposed semantic change in Context Workbench. Use for KPI meaning, ambiguity, ownership, effective dates, or approval-impact review.
---

# Review meaning

Status: procedure scaffold; not a runtime-validated integration.

Read [the shared operating contract](../README.md#shared-operating-contract) before proceeding. Require a checkout at a known revision; resolve the paths below from its root.

## Procedure

1. Identify the domain, business question, current authoritative Metric View or institutional source, and definition owner. Distinguish approved definitions from POC assumptions and draft Pages.
2. Describe current and proposed meaning side by side: grain, qualifying records, dates/timezone, aggregation, exclusions, units, defaults, and unknowns. Reference the executable formula rather than copying it into a competing definition.
3. Trace affected Pages, Metric Views, Agent examples, sources, and benchmark expectations. Hand unresolved links to cw-verify-bindings.
4. Classify the change as clarification, structural mapping, or business-meaning change. Treat changed record inclusion or calculation as semantic even when presented as an optimization.
5. Prepare boundary examples with expected differences before testing. Identify which expectations require owner confirmation.
6. For a semantic change, prepare the decision record with owner, reason, effective date, policy reference, affected versions, and status. Record approval only when supplied by the authorized owner; preserve superseded history.
7. Hand approved expectations to cw-evaluate-genie and an authorized implementation to cw-deploy-context.

## Existing entry points

Read README.md; domains/marketing/metric_views/adora-kpis.yaml; domains/marketing/benchmarks/answer-key.md.

## Implementation gaps

Definition-record schema, approval persistence, and an automated dependency-impact report remain to be implemented.

## Acceptance example (not executed)

Given a proposal to exclude spend on zero-purchase days from cost per purchase, identify a meaning change, show the affected expectation, and leave the proposal pending owner decision. Do not silently tune the answer key.
