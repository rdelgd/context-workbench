---
name: cw-verify-bindings
description: Inspect Context Workbench asset relationships and Git-to-deployment drift. Use for missing Domain tags, Page related assets, Genie sources, or unexpected live configuration.
---

# Verify bindings and drift

Status: procedure scaffold; not a runtime-validated integration.

Read [the shared operating contract](../README.md#shared-operating-contract) before proceeding. Require a checkout at a known revision; resolve the paths below from its root.

## Procedure

1. Select the domain, Git revision, workspace, and intended bindings. Read the domain README and available receipts; do not reuse pilot IDs for another target.
2. Inventory intended Domain membership, Page related assets/sources, Metric View dependencies, and Agent data/document sources.
3. Inspect existing verification code and its read/write behavior. For Marketing, use the documented relationships.py verify path with the deployment's receipt and explicit profile; do not invoke apply to diagnose.
4. Compare authored fields with independent live readback. Preserve both values; normalize only documented server-generated differences. Distinguish content drift from relationship drift.
5. Report matched, mismatched, and unavailable checks separately. A missing grant does not prove a missing object. A receipt records intent/history, not current truth.
6. State coverage limits. Marketing verification checks managed Page link IDs; it cannot establish the absence of extra UI-created links. Document retrieval requires a cited retrieval test beyond configured Volume readback.
7. Propose reconciliation in Git or an authorized deployment; never overwrite live changes automatically. Hand semantics disputes to cw-review-meaning and approved repairs to cw-deploy-context.

## Existing entry points

Read domains/marketing/README.md; domains/marketing/deploy/relationships.py; domains/marketing/deploy/relationships.dev.json; domains/marketing/deploy/relationships.dev.receipt.json.

## Implementation gaps

Generic content diffing and complete extra-link discovery remain gaps; inspect the current API/tool capabilities before claiming coverage.

## Acceptance example (not executed)

Given one missing managed Page link and an inaccessible Agent config, report one mismatch and one unavailable check. Do not label the entire deployment synchronized or repair it automatically.
