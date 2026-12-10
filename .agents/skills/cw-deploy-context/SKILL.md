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

## Metric View workflow: author, render, deploy, validate

1. **Author.** Keep the canonical Databricks YAML in the domain's `metric_views/` directory. Put upstream view or table DDL in `sources/` and read-only reconciliation queries in `validation/`. Do not check in a second hand-maintained definition as deployment SQL. If a formula, grain, or filter changes business meaning, use `cw-review-meaning` before treating it as approved.
2. **Render locally.** Use the domain's renderer to bind the approved source and target identifiers and wrap the YAML in `CREATE OR REPLACE VIEW … WITH METRICS LANGUAGE YAML`. Preserve YAML indentation and inspect the rendered DDL before submitting it. For a layout- or format-only refactor, compare the actual before/after renderer output byte for byte using the same bindings. Rendering is a local check and does not create a Unity Catalog object.
3. **Deploy only when authorized.** Confirm the effective identity, workspace, warehouse, and target identifiers. Inspect what upstream DDL would create or replace and apply it first only if needed and authorized. Submit the rendered statement unchanged to the target SQL warehouse, verify successful execution, and read back the deployed Metric View against the rendered definition and target bindings. Record the Git revision, target and statement ID.
4. **Validate after deployment.** Run the domain's read-only checks on the same target and compare key results with an independently checked source slice or expected result. Record the data window, expectation, and any mismatch. For Adora, include spend on zero-purchase days when reconciling cost per offline purchase. A successful deployment is not evidence that the KPI is correct.

Report **Rendered**, **Deployed**, and **Validated** separately. Mark unperformed live checks as **not run**. If the YAML renders but no statement was submitted, do not claim a live change; if execution succeeds but reconciliation fails, record the mismatch rather than reporting validation as passed.

For the Adora example, use the [Marketing build order](../../../domains/marketing/README.md#build-order), [canonical YAML](../../../domains/marketing/metric_views/adora-kpis.yaml), [upstream view SQL](../../../domains/marketing/sources/adora-poc-source.sql), and [reconciliation SQL](../../../domains/marketing/validation/validate-adora-poc-kpis.sql).

## Existing entry points

Read domains/marketing/README.md; domains/marketing/deploy/render_assets.py; domains/marketing/deploy/domain_pages.py; domains/marketing/validation/validate-adora-poc-kpis.sql.

## Implementation gaps

A cross-domain deployment planner, automated recovery, and release manifests are not provided by this scaffold.

## Acceptance example (not executed)

Given a Page update followed by a failed Metric View deploy, report partial deployment with IDs and readback gaps. Do not report a successful release or run the disposable lifecycle demo as recovery.
