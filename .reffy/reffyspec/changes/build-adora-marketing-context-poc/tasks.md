## 1. Prepare the dev build

- [ ] 1.1 Confirm the dev workspace/profile, target bindings, permissions and feature availability. Identify a representative business-user identity for entitlement verification.
- [ ] 1.2 Obtain the governed Adora source, KPI guidance, and Adora and marketing-arm documentation. Confirm James Murtha's Volume/document handoff and route source or modeling gaps to data engineering.
- [x] 1.3 Set up `domains/marketing/` with source definitions, target bindings, and a runbook that identifies dependencies and manual steps. [Marketing build runbook](../../../../domains/marketing/README.md)

## 2. Build and prove the assets

- [ ] 2.1 Build the Marketing Domain and four draft Pages in dev. Record source references, campaign conventions, and Marketing approval status.
- [x] 2.2 Assess the candidate Adora KPIs using the linked analysis, then build and check the Metric View against reference calculations. Verify source grain and any creative-attribute join fanout, distinguish Meta View Content from attributed offline purchases, and record the limits of cross-brand purchase comparisons. Include a campaign with spend on zero-purchase days and validate offline purchase cost across matching campaign and date slices. [Adora data analysis summary](../../../artifacts/adora_data_analysis_summary.md) · [Dev evidence](../../../artifacts/Marketing_POC_Friday_Readout_v2.md)
- [x] 2.3 Build the scoped Genie Agent with Metric View, example questions, and instructions. Attach the Adora document Volume and verify cited retrieval in Agent mode. On Dec 7, a fresh Agent-mode conversation cited both KPI files. [Volume evidence](../../../../domains/marketing/volumes/README.md)
- [ ] 2.4 Rebuild the context from a Git revision in a clean dev target using documented prerequisites. Record status, build method, manual steps, and evidence for every named asset and Page. Compare deployed definitions and bindings with the recorded Git revision after deployment and before benchmarking, and record how any differences were resolved. [Drift protection evidence](../../../artifacts/Marketing_POC_Friday_Readout_v2.md#drift-protection)
- [x] 2.5 Script and demonstrate REST create, incremental update, and delete for a disposable Domain and one Page. The Dec 7 run verified both objects entirely through REST and confirmed their deletion. [Lifecycle evidence](../../../artifacts/Marketing_POC_Friday_Readout_v2.md#3-api-lifecycle-create-update-delete)
- [ ] 2.6 Verify the data-team `MANAGE PAGES` control and business-user access through Genie One. Record effective access to intended context and whether Workday and raw marketing tables are inaccessible. Escalate any exposure.
- [x] 2.7 Define the desired asset relationships in Git. Apply and verify the Domain tags, create and read back Adora Page related asset links, and verify the Agent's Metric View and Volume bindings. Retry the apply without duplicates and demonstrate detection of a missing relationship. Record unsupported link types or verification gaps. [Dev relationship inventory](../../../../domains/marketing/README.md#asset-relationships)

## 3. Evaluate the three arms

- [ ] 3.1 Freeze the exact ten baseline prompts, agree the two or three institutional cases and answer key, and preserve Arm A with its caveats. Grade Arm A once the key is agreed. [Draft answer key](../../../../domains/marketing/benchmarks/answer-key.md)
- [ ] 3.2 Run B and C against the curated Agent using the fixed question set. Record context differences, per-question evidence and scores, counts run and passed, and pass rates. For institutional cases, check Page use and whether answers avoid unsupported ownership inferences.
- [ ] 3.3 Review the offline cost discrepancy, missing Lexus Distribution spend, and Workday/ownership finding. Record whether each was reproduced or addressed. If C fails to improve institutional answers, reassess the org-arm Page pattern before applying it to Auto Distribution.

## 4. Report, review, and hand off

- [ ] 4.1 Complete the December 4 readout with a one-sentence headline, asset and lifecycle evidence, three-arm status and caveats, key findings, decisions, and next-week actions. Attach the agreed questions if C is pending.
- [x] 4.2 Record the Marketing confirmation owner, BA promotion owner/timing, and DGTL-14738 target close date, or mark each unresolved decision and identify the person to follow up with. [Decision status and follow-up contacts](../../../artifacts/Marketing_POC_Friday_Readout_v2.md#6-decisions-needed)
- [ ] 4.3 Finish remaining assets and the full three-arm benchmark, obtain CorrDyn's build review, and update the v3 build steps with lessons and manual operations.
- [ ] 4.4 Attach the final evidence and documented reassessment outcomes to DGTL-14738 and record closure once the build, evaluation, review, and v3 update are complete.

## 5. Extend pre-flight testing after the clean Adora rebuild

- [ ] 5.1 Use the completed single-item REST lifecycle as a baseline. Verify supported Domain create, read, update, and delete operations on disposable dev fixtures, then test batch create with valid inputs, exact replay, and a mixed valid/invalid batch. Record IDs, errors, duplicates or partial results, supported interfaces, and cleanup readback.
- [ ] 5.2 Create a disposable draft Knowledge Page fixture with headings, lists, a table, a link, and an image. Compare submitted Markdown, API readback, and a sanitized workspace screenshot. Record supported and unsupported formatting. In a fresh conversation on the selected owner surface, test whether Genie cites the Knowledge Page and record the result separately from the Volume probe.
- [ ] 5.3 Review DVAA naming rules and the current Unity Catalog inventory. Compare a central context schema with a business-owned layout using asset ownership, grants, edit rights, naming, and one cross-domain example. Record the recommendation and decision status before any migration work.
- [ ] 5.4 Version SQL examples for Adora spend and CTR using a fixed November slice. Verify with independent SQL on a pinned data cut. Add a held-out missing-lead-attribution probe and verify that the Agent explains the gap. Record the Agent revision, SQL evidence, and accuracy separately from Page citation results. If the Agent changes after B/C, record the revision and rerun the affected comparison under matching settings.

## 6. Extend Marketing and capture reuse evidence

- [ ] 6.1 Inventory existing Marketing documentation in Notion and map the business areas, priorities, candidate owners, and evidence. Mark inferred or conflicting findings as provisional and record gaps for Marketing review.
- [ ] 6.2 Extend the dev Marketing Domain with draft Pages for the documented business areas and key priorities. Record source links, draft status, owner confirmation needs, and dev readback for each Page.
- [ ] 6.3 Prioritize Metric View candidates from explicit KPIs and implied project measures. Record the business question, proposed definition, grain, candidate source and owner, approval status, and blockers. Identify Adora coverage to extend and agree which candidates are ready to implement.
- [ ] 6.4 Exercise applicable Context Workbench skills during the Adora rebuild and follow-up work. Capture workflow outcomes and hours spent hands-on, blocked, and on rework by stage. Use the observations to estimate effort for another domain or business area and record assumptions and gaps.
- [ ] 6.5 Prepare sanitized, reusable templates and test cases in Git for wider Servco and SPARK use. Confirm how the wider Marketing work and handoff will be tracked with the delivery owner.
