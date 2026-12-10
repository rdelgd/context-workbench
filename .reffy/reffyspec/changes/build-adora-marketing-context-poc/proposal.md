# Build the Adora Marketing context layer POC in dev

## Why

The December 3 Genie One baseline found inconsistent cost per offline purchase, missed Lexus Distribution spend, and unsupported campaign ownership inferred from Workday. The Marketing POC uses Adora to test whether governed metrics, Pages, and a scoped Genie Agent can improve those answers and whether the data team can rebuild and maintain the context from Git. The December 4 check-in reports progress and decisions. Completion requires the follow-up build, benchmark, and review.

## Jira tracking

- [REQ-2200](https://servco.atlassian.net/browse/REQ-2200) is the official Jira request for Context Layer pre-flight. The Adora Marketing POC tests the build and validation approach in dev before it is applied to Auto Distribution.
- [DGTL-14738](https://servco.atlassian.net/browse/DGTL-14738) tracks delivery of the Adora POC. Capture the Git rebuild steps and any manual work, Domain and Page lifecycle evidence, and benchmark results against this delivery ticket. Closing it and updating the v3 build guide satisfy the Marketing POC portion of REQ-2200; the broader Auto Distribution handoff has separate close conditions.

## What Changes

- Create the Marketing Domain, one Adora Page and three marketing-arm Pages, one Adora Metric View, and one Genie Agent with the Metric View and the Adora document Volume, all for the dev POC. Keep definitions, configuration, rebuild steps, and evaluation evidence under `domains/marketing/`.
- Version and deploy the relationships that make these assets a context layer. Prove that Git can recreate Marketing Domain membership and Adora Page links alongside the Agent's configured sources, then read them back to detect drift.
- Demonstrate REST create, incremental update, and delete on a disposable Domain and one Page. Record before and after state, any UI steps, and the decision to revisit the approach if update or delete requires ClickOps.
- Grade the saved Genie One baseline and run the same ten questions against the curated Agent with the Metric View, then with Domain and Page context available. Check institutional answers and Page use, and verify effective business-user access to Workday and raw marketing data.
- Complete the Friday readout with the actual state, findings, open decisions, and next steps. Finish outstanding assets and evaluations, get CorrDyn review, update the v3 build guide, and close DGTL-14738 when the evidence and follow-up decisions are recorded.

## Scope

Dev is the build and evaluation target. Page wording, KPI coverage, and deployment tooling can be provisional for the POC if their sources, assumptions, and limitations are recorded. Marketing confirmation and the BA promotion owner and timing are decisions for the readout. Any BA deployment belongs to a later release.

## Impact

Affected capability is `build-adora-marketing-context-poc`. Expected implementation paths are `domains/marketing/`, the DGTL-14738 readout and evidence, and the v3 build guide.

## Reffy References

- [Marketing_POC_Friday_Readout_v2.md](../../../artifacts/Marketing_POC_Friday_Readout_v2.md) defines the artifact inventory, lifecycle demo, benchmark, decisions, and follow-up.
- [Adora_Genie_One_Baseline_2026-12-03.md](../../../artifacts/Adora_Genie_One_Baseline_2026-12-03.md) preserves Arm A, the exact prompts, known issues, and evaluation caveats.
- [adora_data_analysis_summary.md](../../../artifacts/adora_data_analysis_summary.md) informs KPI assessment with observed source grain, join fanout, and attribution caveats to verify against the selected dev source.
- [REQ-2200.md](../../../artifacts/REQ-2200.md) records the pre-flight scope, Git rebuild expectations, and handoff context. Use the live Jira request above for current tracking.
- [domain-first-context-workbench.md](../../../artifacts/domain-first-context-workbench.md) informs the Marketing directory and dependency boundaries.
