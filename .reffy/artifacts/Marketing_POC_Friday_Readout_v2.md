# Marketing Context Layer Proof of Concept

**Friday check-in readout** · DGTL-14738 · Roberto Delgado · Dec 4, 2026

---

## 1. Headline

One sentence on where the proof of concept stands.

> The Marketing Domain and Adora Page are live as drafts in dev alongside the provisional Metric View and Genie Agent. Cited document retrieval passed on Dec 7. The remaining Pages and formal benchmark are pending.

## 2. Artifact status

Built in dev. "Built how" records whether the artifact rebuilds from context-workbench or needed a manual (ClickOps) step.

| Artifact | Status | Built how | Evidence / notes |
|---|---|---|---|
| Marketing Domain | Draft in dev | REST from Git inputs | `domains/b0f2cf99-c777-4d99-bed5-b841317da14e`, governed tag `Marketing POC Dev` |
| Page: Adora | Draft in dev | REST from Git inputs | Dec 4 readback matched Git for `pages/cdbeabc3-b9e9-4fcf-8383-8d9f3b2af5a4`. |
| Pages: three marketing arms | Three draft files in Git | REST deployment pending | Brand Marketing is named in the baseline. Distribution and Retail are provisional names pending Marketing confirmation. |
| Metric View (Adora KPIs) | Live in dev | Source view via CLI and Metric View via Statement Execution REST API | `hawaii_dev.adora.adora_poc_kpis`. November validation checked 29 campaigns with zero cost mismatches, including 14 campaigns with spend on zero-purchase days and a defined purchase cost. |
| Genie Agent | Live with Metric View | CLI from Git configuration | `01f1ef7eab2312d291a8aa5b1b4e338a`. Smoke test generated a `MEASURE()` query against the configured Metric View. |
| Volume (Adora documents) | Cited retrieval verified | Managed Unity Catalog Volume configured through the Genie API | A fresh Dec 7 Agent-mode response cited both the Markdown and PDF KPI files. [Volume evidence](../../domains/marketing/volumes/README.md) |

### Asset relationships

Rebuilding and verifying the relationships from Git is a core POC acceptance check. The Dec 4 dev build verified the following:

- **Domain membership.** A read-only check found both tags missing. The build then applied and verified `Marketing POC Dev` on the Metric View and Genie Agent. The backing view and raw table had no Marketing Domain tag.
- **Adora Page links.** The Asset Link API created and read back both **Related Assets**, including the Metric View as a Unity Catalog asset. A repeat apply returned the same link IDs. A read-only test using a nonexistent link ID flagged the missing relationship. [Page link receipt](../../domains/marketing/deploy/relationships.dev.receipt.json)
- **Agent sources.** Readback confirmed the Metric View and managed Volume bindings. On Dec 7, an Agent-mode probe cited both KPI files. The benchmark still needs to show whether Genie uses the Page relationships. [Rebuild and verification commands](../../domains/marketing/README.md#asset-relationships)

## 3. API lifecycle: create, update, delete

Before and after state for each operation on the Domain and one Page.

| Operation | Domain | Page | Manual step needed? |
|---|---|---|---|
| Create | REST created the disposable draft Domain and GET confirmed it | REST created a disposable draft Page under that Domain and GET confirmed it | None |
| Incremental update | REST changed the description and preserved the subtitle | REST changed the description and preserved the Page body and title | None |
| Delete | REST deleted the disposable Domain and GET confirmed it was absent | REST deleted the disposable Page first and GET confirmed it was absent | None |

The full Dec 7 run in Hawaii dev used Domain `adora-demo-c7d5b765-70b8-496a-9451-52134e0e6f6e` and Page `16b1e68c-b843-4837-be1c-1262f78f77ec`. The Marketing POC Domain and Adora Page remain in draft. [Runbook and source assets](../../domains/marketing/README.md)

### Drift protection

Treat drift protection as a safeguard for every context layer. A Page edit in the UI can change the meaning Genie uses while the reviewed definition and benchmark evidence in Git still describe the previous version. Scripted create, update, and delete let the team apply the intended state from Git, including removing retired context.

- **Prevent unreviewed changes.** Limit `MANAGE PAGES` on the Marketing Domain to the data team, as specified in v3. Record any manual changes in Git so the reviewed definition can be rebuilt.
- **Detect and reconcile differences.** Record the Git revision and deployed asset IDs. Compare the deployed Domain, Pages, Metric View, and Genie Agent configuration with that revision after deployment and before benchmarking. Capture any differences and review them before changing Git or redeploying.
- **POC evidence.** REST create, targeted update, and delete passed on the disposable Domain and Page. The effective `MANAGE PAGES` review remains open.

Roberto identified Jason Cairns’s white paper *Automotives in Context: Notes from an Early Investigation into a Context Layer for Servco* (December 3, 2026) as supporting this safeguard.

## 4. Benchmark: three arms

The same ten Adora questions, worded identically, run in three configurations. This isolates what each primitive contributes. Arm A is Genie One with no Marketing context (run Dec 3); arms B and C run against the Genie Agent.

| Configuration | Questions run | Passed | Pass rate |
|---|---|---|---|
| A. Genie One baseline, no context (Dec 3) | 10 | Ungraded: 3 correct, 1 honest gap, 6 with issues | Pending answer key |
| B. + Metric View | Pending agreed answer key and formal run | Pending | Pending |
| C. + Domain and Pages | Pending remaining Pages and Agent routing check | Pending | Pending |

- Includes two or three institutional questions (e.g., "What does brand marketing own?") that only Pages can answer. These test whether Genie can surface institutional knowledge.
- Page content is drafted from existing material, not confirmed by Marketing. This arm tests whether Genie routes to and uses Pages, not whether the content is true.
- If arm C isn't ready, the agreed question set is itself a v3 acceptance criterion.
- Baseline caveats: Genie One carried context between conversations, and the run used data-team permissions. Full log: *Adora_Genie_One_Baseline_2026-12-03.md*.
- The [ten exact baseline prompts](../../domains/marketing/benchmarks/questions.md) are in Git. Q6 and Q10 are candidate institutional cases pending agreement. The Agent smoke test used a separate prompt.
- The uploaded KPI guidance informed the [draft answer key](../../domains/marketing/benchmarks/answer-key.md). Numeric reference results and reviewer agreement are pending.

## 5. Findings

From the Genie One baseline (Dec 3):

- **Same metric, two answers.** Cost per offline purchase for the Trucks campaign came back as $26.76 in one question and ~$375 in another; the first filtered spend to days with a purchase. Case for a single Metric View definition.
- **Naming convention dropped $20.7K.** Asked Distribution vs. Retail, Genie said Lexus ran no Distribution campaigns; two Lexus "DTR_Dist" campaigns spent $20,689 in November. Case for Pages on campaign naming conventions.
- **Workday reachable through Genie One.** To answer "Keith's team," Genie queried employee records and attributed all live campaigns to one team with no ownership data. Need to confirm business users' entitlements can't reach Workday or raw marketing tables.

**Dec 10 follow-up.** The checked-in November KPI reconciliation passed on Hawaii dev against Git revision `fa8a1f5` and the source data available at run time. It checked 29 campaigns and found zero cost mismatches. Fourteen campaigns had a defined purchase cost and spend on zero-purchase days, and 14 had no defined purchase cost. This verifies the Metric View calculation against the provisional source for November. The scored Q4/Q9 comparison, Lexus classification, and business-user entitlement checks are still open. [Validation SQL](../../domains/marketing/validation/validate-adora-poc-kpis.sql) · [Databricks query history](https://adb-4192082222593323.3.azuredatabricks.net/sql/history/01f1f4f7-e12e-1ce8-b59b-81eecd3e7c4d?o=4192082222593323)

## 6. Decisions needed

Decision status as of Dec 10, 2026. Roberto Delgado is the POC delivery assignee and the follow-up contact for the open decisions below. [DGTL-14738](https://servco.atlassian.net/browse/DGTL-14738)

| Decision | Status | Follow up with |
| --- | --- | --- |
| Marketing Page confirmation | Open. Jira calls for a named Marketing contact before use beyond dev. The approver is still unassigned in the evidence reviewed. | Roberto Delgado to confirm the Marketing approver. |
| BA promotion owner and timing | Open. Jira scopes BA promotion to a later release. The owner and timing remain unresolved. | Roberto Delgado to confirm the owner and timing for the later release. |
| DGTL-14738 target close date | Open. Jira shows Backlog with no due date. The clean rebuild, benchmark, CorrDyn review, and v3 update determine closure. | Roberto Delgado to set the target date once the remaining work is scheduled. |

## 7. Kill criteria

- If update or delete for Domains or Pages needs ClickOps: document the manual step and reassess the build approach before Auto Distribution.
- If arm C doesn't improve answers on the institutional questions: rethink the org-arm Page pattern before committing Auto Distribution to it.

## 8. Next week

- [ ] Close remaining artifacts
- [ ] Run the full three-arm benchmark
- [ ] CorrDyn review of the build
- [ ] Update the v3 build steps with what was learned, including how to prevent, detect, and reconcile drift

## 9. Build issues and resolutions

Add new issues here as they occur. Keep the exact error or evidence, the affected build step, the action taken or owner needed, and the check that confirms resolution. Carry rebuild instructions into the runbook and lessons into v3.

### Resolved during the build

- **Genie Volume retrieval.** The Dec 3 update returned `VOLUME_INDEX_FEATURE_PREVIEW_NOT_ENABLED`. Dec 4 searches returned `SOURCE_UNAVAILABLE` even after the filenames were simplified. Genie Code reported reattaching the Volume and restoring its description. On Dec 7, Genie cited both KPI files in a fresh Agent-mode conversation. The earlier failure's cause and recovery time remain unverified. [Probe evidence](../../domains/marketing/volumes/README.md)
- **Knowledge Pages availability.** The initial Hawaii dev REST create returned `Knowledge pages are not enabled for this account`. On Dec 4, the same profile created the Adora draft and read it back from the Marketing Domain. The stored draft matched Git. On Dec 7, the disposable Page lifecycle passed. Scoped `MANAGE PAGES` verification remains open. [Page permissions](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/pages#permissions)
- **Lifecycle script compatibility.** Databricks rejected a generated Domain ID that began with a digit. The Page GET after delete also used a plain-text `does not exist in account` response. The script now prefixes disposable Domain IDs with `adora-demo-` and recognizes that Page response. The earlier disposable objects were confirmed absent before a fresh full run passed.
- The CLI rejected cached credentials from an older CLI version. Reauthenticated with OAuth for `hawaii-dev-workspace` and verified the signed-in workspace identity.
- Domain creation requires an existing governed tag. The Domain GET also returned `Domain not found` as plain text on first creation. Created the POC tag, handled the CLI's not-found response in the script, and verified REST create, incremental update, and delete on a disposable Domain.
- Dev discovery found raw and foreign Adora copies. A governed primary source was unconfirmed. Roberto approved a narrow raw-backed dev view for the POC. Verified the source grain and reconciled the Metric View across 29 November campaigns with zero cost mismatches.
- The experimental CLI query helper stripped Metric View YAML indentation and the first deploy failed with `METRIC_VIEW_INVALID_VIEW_DEFINITION`. Submitted the rendered SQL in the Statement Execution REST request and verified successful deployment and KPI queries.
- The original storage location resolved to an empty external Volume. Roberto provisioned a managed Volume and uploaded both KPI files. Verified the file listing and later retrieved both files through Genie.
