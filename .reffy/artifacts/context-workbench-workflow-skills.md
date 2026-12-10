# Context Workbench workflow skills

This note captures the Context Workbench procedures introduced in [PR #1](https://github.com/rdelgd/context-workbench/pull/1) and the Metric View deployment workflow refined in [PR #4](https://github.com/rdelgd/context-workbench/pull/4). Based on Git revision `2ddee50`. Marketing/Adora is the worked example; its folder layout and workspace bindings are not a contract for every domain.

## Workflow and handoffs

| Skill | Use it when | Evidence to carry forward |
| --- | --- | --- |
| [`cw-review-meaning`](../../.agents/skills/cw-review-meaning/SKILL.md) | A KPI, grain, filter, date rule, or ownership claim needs review. | Record the current and proposed meaning, boundary cases, and approval status. Reference the executable Metric View rather than copying its formula. Hand reviewed expectations to evaluation and authorized changes to deployment. |
| [`cw-verify-bindings`](../../.agents/skills/cw-verify-bindings/SKILL.md) | You need to confirm which Domain, Page, Metric View, and Genie assets are wired together or investigate drift. | Compare Git intent with live readback. Report matches, mismatches, and unavailable evidence separately. A configured volume does not prove document retrieval; test for a citation. |
| [`cw-deploy-context`](../../.agents/skills/cw-deploy-context/SKILL.md) | You need to prepare or apply a reviewed build. | Confirm the target, warehouse, identity, and scope. Record what was rendered, actually deployed and read back, and independently validated. Keep draft Pages in draft state. |
| [`cw-evaluate-genie`](../../.agents/skills/cw-evaluate-genie/SKILL.md) | You need a baseline, regression check, or context experiment. | Fix the surface, permissions, data cut, and expectations before scoring. Compare interpretation and citations separately from SQL execution. An honest gap can pass: no trusted campaign lead attribution means cost per View Content cannot stand in for cost per lead. |
| [`cw-optimize-context`](../../.agents/skills/cw-optimize-context/SKILL.md) | A reproducible failure points to context, bindings, retrieval, or source data. | Check competing explanations, make the smallest supported change, and rerun held-out cases under comparable conditions. Route any change in business meaning back through review. |

## What changed for Metric Views

1. **Author.** Keep one canonical [Adora Metric View YAML](../../domains/marketing/metric_views/adora-kpis.yaml). Keep the [upstream view SQL](../../domains/marketing/sources/adora-poc-source.sql) and [read-only reconciliation SQL](../../domains/marketing/validation/validate-adora-poc-kpis.sql) separate. The upstream SQL creates or replaces a standard Unity Catalog view, not a table.
2. **Render locally.** Bind the approved source and target and generate Databricks DDL from YAML. Preserve indentation. For format-only changes, compare the before/after DDL with identical bindings.
3. **Deploy when authorized.** Apply needed upstream DDL first, submit the rendered Metric View statement unchanged to the selected warehouse, then read back the definition and bindings. Record the Git revision, target, and statement ID.
4. **Validate independently.** Reconcile against source evidence using the same target and date window. Adora’s offline purchase cost check includes spend on zero-purchase days. Report **Rendered**, **Deployed**, and **Validated** separately; mark any live step that was skipped as **not run**.

See the [Marketing build order](../../domains/marketing/README.md#build-order) and [shared operating contract](../../.agents/skills/README.md#shared-operating-contract). The five skills are repository-local procedures, not installed or published Unity Catalog skills. They add no deployment or benchmark runner. The YAML refactor preserved the rendered SQL in its parity check; those PRs did not run a live deployment.
