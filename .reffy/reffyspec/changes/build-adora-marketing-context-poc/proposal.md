# Build the Marketing context layer in dev, starting with Adora

## Why

The December 3 Genie One baseline found inconsistent cost per offline purchase, missed Lexus Distribution spend, and unsupported campaign ownership inferred from Workday. The Marketing POC uses Adora to test whether governed metrics, Pages, and a scoped Genie Agent can improve those answers and whether the data team can rebuild and maintain the context from Git. The December 4 check-in reports progress and decisions. Completion requires the follow-up build, benchmark, and review.

Tausif's feedback extends the pre-flight to the rest of Marketing and asks for evidence that the build practices can transfer to other domains and the Australian SPARK team. Finish the clean Adora rebuild and capture its evidence first. Use that baseline to guide the wider Marketing build and reuse decisions.

## Jira tracking

- [REQ-2200](https://servco.atlassian.net/browse/REQ-2200) is the official Jira request for Context Layer pre-flight. The Adora Marketing POC tests the build and validation approach in dev before it is applied to Auto Distribution.
- [DGTL-14738](https://servco.atlassian.net/browse/DGTL-14738) tracks delivery of the Adora POC. Capture the Git rebuild steps and any manual work, Domain and Page lifecycle evidence, and benchmark results against this delivery ticket. Closing it and updating the v3 build guide satisfy the Marketing POC portion of REQ-2200; the broader Auto Distribution handoff has separate close conditions.
- Confirm with the delivery owner how to track the wider Marketing work and SPARK handoff under the pre-flight. Record the agreed ticket or follow-up alongside the Adora milestone.

## What Changes

- Create the Marketing Domain, one Adora Page and three marketing-arm Pages, one Adora Metric View, and one Genie Agent with the Metric View and the Adora document Volume, all for the dev POC. Keep definitions, configuration, rebuild steps, and evaluation evidence under `domains/marketing/`.
- Version and deploy the relationships that make these assets a context layer. Prove that Git can recreate Marketing Domain membership and Adora Page links alongside the Agent's configured sources, then read them back to detect drift.
- Demonstrate REST create, incremental update, and delete on a disposable Domain and one Page. Record before and after state, any UI steps, and the decision to revisit the approach if update or delete requires ClickOps.
- Grade the saved Genie One baseline and run the same ten questions against the curated Agent with the Metric View, then with Domain and Page context available. Check institutional answers and Page use, and verify effective business-user access to Workday and raw marketing data.
- Complete the Friday readout with the actual state, findings, open decisions, and next steps. Finish outstanding assets and evaluations, get CorrDyn review, update the v3 build guide, and close DGTL-14738 when the evidence and follow-up decisions are recorded.
- Extend the disposable dev tests to cover the complete Domain REST lifecycle and batch create, including replay, an invalid item, partial outcomes, and cleanup. Test Knowledge Page Markdown and image rendering in the workspace. Verify Knowledge Page citations in a separate conversation.
- Compare a central Unity Catalog context schema with a layout that keeps data and Metric Views under business ownership. Use DVAA naming standards, the current catalog structure, grants, and a cross-domain example to document a layout recommendation.
- Add validated SQL examples to the scoped Adora Agent. Test spend and CTR for a fixed November slice and test how the Agent handles missing campaign-level lead attribution. Keep the original benchmark prompts held out.
- Use existing Marketing documentation in Notion to extend the Marketing Domain with draft business-area and priority Pages and to build a prioritized list of candidate KPIs and Metric Views. Record evidence, inferred meaning, and approval status for each candidate.
- Exercise the relevant repository workflows, measure hands-on time, blocked time, and rework, and package reusable templates and tests for other Servco domains and SPARK.

## Scope

Dev is the build and evaluation target. Page wording, KPI coverage, and deployment tooling can be provisional for the POC if their sources, assumptions, and limitations are recorded. Marketing confirmation and the BA promotion owner and timing are decisions for the readout. Any BA deployment belongs to a later release.

The initial four Pages are the Adora milestone. The broader draft Page inventory follows the business areas and priorities evidenced in Marketing documentation. Additional Metric View implementation depends on governed sources and reviewed KPI meaning. The Unity Catalog comparison produces a recommendation for review. Any catalog migration or SPARK deployment requires a separate implementation decision. Use sanitized material for cross-team reuse and keep Servco-specific notes in their authorized locations.

## Impact

Affected capability is `build-adora-marketing-context-poc`. Expected implementation paths are `domains/marketing/`, the DGTL-14738 readout and evidence, and the v3 build guide.

## Reffy References

- [context-layer-work-log-001.md](../../../artifacts/context-layer-work-log-001.md) records Tausif's expanded scope and the recommended Adora-first sequence, platform tests, Marketing discovery, and SPARK handoff.
- [context-workbench-workflow-skills.md](../../../artifacts/context-workbench-workflow-skills.md) identifies the procedures to exercise and the evidence to capture during the rebuild.
- [Marketing_POC_Friday_Readout_v2.md](../../../artifacts/Marketing_POC_Friday_Readout_v2.md) defines the artifact inventory, lifecycle demo, benchmark, decisions, and follow-up.
- [Adora_Genie_One_Baseline_2026-12-03.md](../../../artifacts/Adora_Genie_One_Baseline_2026-12-03.md) preserves Arm A, the exact prompts, known issues, and evaluation caveats.
- [adora_data_analysis_summary.md](../../../artifacts/adora_data_analysis_summary.md) informs KPI assessment with observed source grain, join fanout, and attribution caveats to verify against the selected dev source.
- [REQ-2200.md](../../../artifacts/REQ-2200.md) records the pre-flight scope, Git rebuild expectations, and handoff context. Use the live Jira request above for current tracking.
- [domain-first-context-workbench.md](../../../artifacts/domain-first-context-workbench.md) informs the Marketing directory and dependency boundaries.
