## 1. Prepare the dev build

- [ ] 1.1 Confirm the dev workspace/profile, target bindings, permissions and feature availability. Identify a representative business-user identity for entitlement verification.
- [ ] 1.2 Obtain the governed Adora source, KPI guidance, and Adora and marketing-arm documentation. Confirm James Murtha's Volume/document handoff and route source or modeling gaps to data engineering.
- [ ] 1.3 Set up `domains/marketing/` with source definitions, target bindings, and a runbook that identifies dependencies and manual steps.

## 2. Build and prove the assets

- [ ] 2.1 Build the Marketing Domain and four draft Pages in dev. Record source references, campaign conventions, and Marketing approval status.
- [x] 2.2 Assess the candidate Adora KPIs using the linked analysis, then build and check the Metric View against reference calculations. Verify source grain and any creative-attribute join fanout, distinguish Meta View Content from attributed offline purchases, and record the limits of cross-brand purchase comparisons. Include a campaign with spend on zero-purchase days and validate offline purchase cost across matching campaign and date slices. [Adora data analysis summary](../../../artifacts/adora_data_analysis_summary.md) · [Dev evidence](../../../artifacts/Marketing_POC_Friday_Readout_v2.md)
- [ ] 2.3 Build the scoped Genie Agent with Metric View, example questions, and instructions. Attach the Adora document Volume and verify cited retrieval in Agent mode. On Dec 4, the Volume owner could read the KPI file directly and Genie content search still reported the source unavailable. [Volume evidence](../../../../domains/marketing/volumes/README.md)
- [ ] 2.4 Rebuild the context from a Git revision in a clean dev target using documented prerequisites. Record status, build method, manual steps, and evidence for every named asset and Page. Compare deployed definitions and bindings with the recorded Git revision after deployment and before benchmarking, and record how any differences were resolved. [Drift protection evidence](../../../artifacts/Marketing_POC_Friday_Readout_v2.md#drift-protection)
- [ ] 2.5 Script and demonstrate REST create, incremental update, and delete for a disposable Domain and one Page. Capture state before and after each operation. Document UI dependencies and record a reassessment before Auto Distribution if update or delete requires ClickOps.
- [ ] 2.6 Verify the data-team `MANAGE PAGES` control and business-user access through Genie One. Record effective access to intended context and whether Workday and raw marketing tables are inaccessible. Escalate any exposure.
- [x] 2.7 Define the desired asset relationships in Git. Apply and verify the Domain tags, create and read back Adora Page related asset links, and verify the Agent's Metric View and Volume bindings. Retry the apply without duplicates and demonstrate detection of a missing relationship. Record unsupported link types or verification gaps. [Dev relationship inventory](../../../../domains/marketing/README.md#asset-relationships)

## 3. Evaluate the three arms

- [ ] 3.1 Freeze the exact ten baseline prompts, agree the two or three institutional cases and answer key, and preserve Arm A with its caveats. Grade Arm A once the key is agreed. [Draft answer key](../../../../domains/marketing/benchmarks/answer-key.md)
- [ ] 3.2 Run B and C against the curated Agent using the fixed question set. Record context differences, per-question evidence and scores, counts run and passed, and pass rates. For institutional cases, check Page use and whether answers avoid unsupported ownership inferences.
- [ ] 3.3 Review the offline cost discrepancy, missing Lexus Distribution spend, and Workday/ownership finding. Record whether each was reproduced or addressed. If C fails to improve institutional answers, reassess the org-arm Page pattern before applying it to Auto Distribution.

## 4. Report, review, and hand off

- [ ] 4.1 Complete the December 4 readout with a one-sentence headline, asset and lifecycle evidence, three-arm status and caveats, key findings, decisions, and next-week actions. Attach the agreed questions if C is pending.
- [ ] 4.2 Record the Marketing confirmation owner, BA promotion owner/timing, and DGTL-14738 target close date, or mark each unresolved decision and identify the person to follow up with.
- [ ] 4.3 Finish remaining assets and the full three-arm benchmark, obtain CorrDyn's build review, and update the v3 build steps with lessons and manual operations.
- [ ] 4.4 Attach the final evidence and documented reassessment outcomes to DGTL-14738 and record closure once the build, evaluation, review, and v3 update are complete.
