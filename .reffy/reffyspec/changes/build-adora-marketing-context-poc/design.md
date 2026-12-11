# Design

## Repository and dev target

Use `domains/marketing/` as the home for the Domain, Page bodies and metadata, Metric View definition, serialized Agent configuration, Volume and document references, deploy inputs, and benchmark evidence or durable links. A short runbook identifies the Git revision, target bindings, owned assets, upstream prerequisites, execution order, and manual steps. Separate logical names from deployed IDs. Start with the simplest supported native deployment paths. Use a Marketing-scoped bundle where it simplifies a rebuild.

Resolve the selected dev profile and target catalog, schema, and warehouse at implementation time. Data engineering supplies or approves a governed Adora input for the dev Metric View. If a Data 360 primary table is unavailable, record that dependency and use a clearly identified, data-team-approved provisional dev input if one is available. Keep Workday and raw marketing tables out of the Agent's scope. James Murtha supplies the Adora documentation and provisions the Volume. Record its location and document inventory or revision, then check retrieval in Agent mode. [Databricks Volume support in Genie Agents](https://learn.microsoft.com/en-us/azure/databricks/genie-agents/volumes)

Draft the Pages from existing materials and label their Marketing approval status. Explain documented campaign naming conventions and keep the account-name classification provisional until verified. Build distinct View Content and offline purchase measures, and calculate cost per offline purchase as total eligible spend divided by offline purchases over the same slice, including spend on days with zero purchases. Record POC definitions and known gaps such as missing lead attribution or revenue. In Agent instructions, state any ranking and date defaults or ask for clarification. Use separate examples for tuning so the scored prompts and answer key stay held out.

## Asset relationships

Keep the desired relationships in Git alongside the owning domain. Resolve the logical asset names to the dev IDs or qualified names after creation. Apply the Marketing Domain's governed tag to the individual Metric View and Genie Agent. Create the Adora Page's Related Assets through the Knowledge Asset Link API and verify that the Metric View resolves as a Unity Catalog asset in dev. The Agent's Metric View and Volume connections live in its serialized configuration. Each operation should be safe to retry and leave unrelated tags and links in place. [Domain asset assignment](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/domains#assign-assets-to-a-domain) · [Page Asset Link API](https://docs.databricks.com/api/knowledge/v1/asset-link)

Capture tag readback, Page link resource names and target readback, and the Agent's configured sources. The public Page Asset Link API exposes GET for a known link resource name. Keep those identifiers with the deployment evidence and record any limits on enumerating links added in the UI. If a desired link cannot be set or verified through a supported interface, record the error and any manual step as a POC gap. Use the benchmark to test whether Genie follows the relationships in answers. [Page Asset Link API](https://docs.databricks.com/api/knowledge/v1/asset-link)

## REST evidence and permissions

Use the documented Domain and Knowledge Page APIs with the dev workspace identity. Confirm Domain visibility and Page publication state before testing because the APIs describe account-scoped objects. Restrict visibility to the POC audience and use uniquely named disposable objects for the destructive demonstration. Create the Domain before its Page, read back the created state, update an individual field and check that a neighboring field survives, then delete and verify the Page before deleting its Domain. Capture sanitized request and response evidence or durable links. Confirm the data team is the only group granted `MANAGE PAGES` at the relevant scope and record any inherited or administrative access that affects the check. Document any required UI step and its owner. [Domains API](https://docs.databricks.com/api/domains/v1/domain) · [Pages API](https://docs.databricks.com/api/knowledge/v1/page)

## Benchmark method

| Arm | Surface | Context |
| --- | --- | --- |
| A | December 3 Genie One via Sammy (Dev) | Saved run without Marketing context |
| B | Curated Genie Agent | Adora Metric View, with Marketing Domain and Pages unavailable to the run |
| C | Curated Genie Agent | Same Metric View and Agent setup, with Marketing Domain and Pages available to the run |

Use the exact ten prompts in the baseline. Agree the two or three institutional cases within that set before grading. Q6 and Q10 are candidates. For Q10, a correct answer may state the documented ownership boundary or ask for clarification when the Pages lack a person-to-campaign mapping. If reviewers want a new prompt, run it as a supplemental probe alongside the ten-question comparison. Keep the Metric View, Agent instructions, example SQL, Volume configuration, mode, identity, and reference period fixed between B and C wherever possible. Record any differences, the source version or data cut, and the treatment of relative time windows. Document A's data-team permissions, conversation carryover, and single run. A uses a different surface, so A-to-B deltas reflect both the surface and context changes.

Agree a versioned answer key using the Adora KPI documentation and source checks, with grading guidance for honest gaps, unsupported proxy metrics, and Page-grounded institutional answers. Where expected facts are provisional, score consistency with the draft Page and report its approval status. Use Agent mode for comparable B/C runs and capture sources, citations, and SQL where available. Confirm whether the dev Agent can use Pages and record what it actually retrieved. Use a Genie One citation check for additional evidence if needed and label it separately. If Page retrieval is unavailable in the Agent, record C as pending or blocked with the agreed set at the check-in and bring the gap to CorrDyn for resolution before claiming the full benchmark. [Genie Agent evaluation modes](https://learn.microsoft.com/en-us/azure/databricks/genie-agents/monitor/) · [Page retrieval in Genie One](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/pages)

Use an approved representative business-user identity or effective-entitlements evidence for the access check. Verify access to the intended Marketing surface and verify that Workday and raw marketing objects are inaccessible through Genie One. Record the scope tested and escalate any exposure. Keep employee data out of the evidence.

## Platform tests after the Adora rebuild

Use the clean Adora rebuild and the existing single-item lifecycle result as the baseline. For Domain batch create, establish which interface the selected dev workspace supports. Use disposable, uniquely named inputs and compare pre-run state, successful creation, exact replay, mixed valid/invalid results, and final cleanup. Record per-item errors and whether a failure leaves partial results. If the platform lacks a native batch operation, document the gap and label any client-side orchestration separately.

Use a draft Knowledge Page with representative Markdown and an approved test image. Compare source Markdown, API readback, and the rendered workspace Page. Capture a sanitized screenshot and document any formatting or image restrictions. Test Page retrieval in a fresh conversation with a confirmed owner identity and record the surface, Page visibility, and citation target. Treat the managed Volume citations as evidence for the document source only.

Compare a central Unity Catalog context schema with the existing business-owned catalog and schema layout. Use DVAA naming standards, current inventory, grants, and a cross-domain reference to show who owns, can edit, and can use each asset under both options. Record business ownership as the working hypothesis pending the comparison and review.

Use a concrete November spend/CTR slice for the Agent SQL example, with different wording and scope from the scored benchmark. Validate the result independently with total clicks divided by total impressions. Run a separate held-out probe that asks about campaign-level lead attribution and expects an honest gap. Pin the data cut, window, and Agent revision. Evaluate numeric accuracy and Page citations as distinct observations. For any cross-configuration comparison, keep the Agent examples fixed between B and C.

## Marketing expansion and reuse

Map business areas and priorities from authorized existing Notion documentation. Keep source links with each draft Page and label provisional names, owners, and inferred KPI meanings. Prioritize Metric View candidates by business question, source readiness, ownership, and meaning review. Keep a review decision for each candidate before implementing its definition.

Exercise the relevant repository workflows during the clean rebuild and follow-up, and record the procedure, observed result, and evidence. Record hands-on time, blocked time, and rework by stage so estimates distinguish build effort from elapsed time. Put sanitized templates and tests in Git for wider Servco and SPARK use. Retain internal sources and observations in their authorized locations.

## Inputs to resolve during implementation

- Selected dev profile and catalog, schema, and warehouse. Confirm Domain/Page API access and the data-team Page-management group.
- Governed Adora source, KPI reference, source grain, eligible spend rules, and date or ranking defaults. Confirm the three marketing-arm names and working source material.
- James Murtha's Volume and document inventory. Identify a representative business-user test identity and the owner of any access remediation.
- Source and edit access for *Implementing the Context Layer with Auto Distribution* v3. Record who can confirm Marketing Pages, the BA promotion owner and timing, and the proposed DGTL-14738 close date.
- DVAA naming guidance, current Unity Catalog inventory, authorized Marketing Notion sources, suitable disposable dev fixtures, and the tracking and sharing destinations for the wider Marketing and SPARK work.
