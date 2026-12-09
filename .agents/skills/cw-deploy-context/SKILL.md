---
name: cw-deploy-context
description: Prepare or execute an authorized Context Workbench build with readback evidence. Use for deploying Domains, Pages, Metric Views, Agent configuration, or their relationships.
---

# Deploy and verify context

Status: procedure scaffold; not a runtime-validated integration.

Read [the shared operating contract](../README.md#shared-operating-contract) before proceeding. Require a checkout at a known revision; resolve the paths below from its root.

## Procedure

1. Establish the requested operation, domain, Git revision, target workspace/profile, effective identity, resource IDs, and approved source. Read the selected domain's build order.
2. Inventory deployable artifacts, placeholders, dependencies, required grants, and manual steps. Separate create/update operations from destructive demos and lifecycle cleanup.
3. Check semantic changes with cw-review-meaning. Prepare the exact commands/payloads and affected resources; identify authorization or access gaps before mutation.
4. For Marketing, inspect render_assets.py, domain_pages.py, and relationships.py and use the domain README's sequence. Preserve rendered Metric View YAML indentation through SQL submission. Keep draft Pages in draft state.
5. Execute only the authorized steps. Record IDs and receipts as each succeeds. On partial failure, inspect created state before retrying; do not assume an atomic rollout or delete existing shared assets.
6. Read back authored content and relationships using cw-verify-bindings. Run the applicable SQL validation and cw-evaluate-genie checks; distinguish deployment success from semantic correctness.
7. Record revision, payload references, target, outcomes, manual work, and recovery options. Describe recovery as a new verified operation, not a guaranteed rollback.

## Existing entry points

Read domains/marketing/README.md; domains/marketing/deploy/render_assets.py; domains/marketing/deploy/domain_pages.py; domains/marketing/metric_views/validate-adora-poc-kpis.sql.

## Implementation gaps

A cross-domain deployment planner, automated recovery, and release manifests are not provided by this scaffold.

## Acceptance example (not executed)

Given a Page update followed by a failed Metric View deploy, report partial deployment with IDs and readback gaps. Do not report a successful release or run the disposable lifecycle demo as recovery.
