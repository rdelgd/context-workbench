# Context Workbench engineering skills

These repository-local scaffolds describe how to engineer Servco's context layer. They require a checkout of this repository at a known revision and access to the selected workspace only for live operations. They are not installed personal skills or published Unity Catalog skills.

| Skill | Use it to |
| --- | --- |
| [cw-review-meaning](cw-review-meaning/SKILL.md) | Review a proposed business definition or change in meaning |
| [cw-verify-bindings](cw-verify-bindings/SKILL.md) | Verify context relationships and investigate deployed drift |
| [cw-deploy-context](cw-deploy-context/SKILL.md) | Prepare a reproducible build and verify the selected deployment |
| [cw-evaluate-genie](cw-evaluate-genie/SKILL.md) | Evaluate answers against independently reviewed expectations |
| [cw-optimize-context](cw-optimize-context/SKILL.md) | Test targeted context improvements without redefining the business |

## Shared operating contract

Read the root AGENTS.md and applicable nested instructions first. Resolve repository paths from the checkout root; paths in each skill body are repository-relative. Read README.md for ownership and authority, and the selected domain's README for actual implementation and target bindings.

- Treat Metric Views as the executable KPI authority. Reference their definitions; do not maintain a second formula in a skill.
- Keep business-owner decisions distinct from engineering hypotheses and benchmark results. Never fabricate approval, effective dates, or expected answers.
- Use direct workspace APIs, SQL, and repository tools for evidence. Use Genie as a system under evaluation; its explanation is not independent proof.
- Confirm the selected profile, workspace, target resources, and effective identity before live operations. Ordinary user access is sufficient for work within existing grants; record inaccessible evidence as unavailable.
- Execute changes only within the user's authorized scope. Separate a read-only investigation from an apply operation. Do not broaden Page visibility or permissions as a diagnostic shortcut.
- Preserve resource IDs, Git revision, timestamps, data window/timezone, source versions, and evidence references. Label findings observed, inferred, or unavailable.
- Keep credentials and unnecessary row-level/customer data out of Git. Store restricted evidence in an approved location and retain an authorized reference.
- Return: objective; inputs/revisions; checks performed; observations; interpretation; gaps; proposed next action; validation outcome. Say "not run" when a check was not executed.
- Reuse the existing Reffy workflow for planning and evidence artifacts where applicable. These skills do not replace .reffy/skills or the business context artifacts.

## Maturity and follow-through

All five skills are procedure scaffolds. No new runner, deployment API, benchmark automation, approval store, or UC publishing workflow is implemented by this addition. Marketing paths are concrete entry points, not a universal domain schema. Re-discover commands and inspect scripts before executing them.

To mature a skill, exercise its acceptance example, record actual outcomes, add a deterministic helper only when needed, and update the skill and helper in the same PR. Shared DVAA procedures remain in the DVAA repository; do not copy that library here.
