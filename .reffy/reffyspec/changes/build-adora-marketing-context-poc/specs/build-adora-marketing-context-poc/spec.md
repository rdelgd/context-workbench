## ADDED Requirements

### Requirement: Rebuild the Marketing context in dev

The POC SHALL version its definitions, configuration, dependencies, and rebuild instructions under `domains/marketing/`. The dev inventory SHALL include the Marketing Domain, the Adora Page, three marketing-arm Pages, one Adora KPI Metric View, one scoped Genie Agent, and the Adora document Volume provisioned by James Murtha (CorrDyn).

#### Scenario: Rebuild from a Git revision

- **GIVEN** a Git revision, a clean dev target, and the documented source, Volume, and access prerequisites
- **WHEN** an engineer follows the runbook
- **THEN** each asset can be rebuilt or rebound from the versioned inputs and documented manual steps
- **AND** the recorded inventory shows each asset's status, build method, evidence, and any outstanding dependency
- **AND** an Agent-mode probe retrieves and cites an Adora document from the attached Volume

#### Scenario: Use provisional context in dev

- **WHEN** Marketing approval, KPI precision, or a source detail is still pending
- **THEN** the draft assets identify their source and assumptions, mark the gaps, and record an owner or next action
- **AND** the Pages remain scoped to the dev POC pending Marketing confirmation

### Requirement: Rebuild and verify context layer relationships

The POC SHALL version the intended relationships between the Marketing Domain, Adora Page, Metric View, Genie Agent, and document Volume. The build SHALL apply them through supported interfaces and verify the deployed connections against Git. A relationship that cannot be applied or verified SHALL be recorded as an open POC gap with the supporting evidence.

#### Scenario: Build the relationships after asset creation

- **GIVEN** the Git relationship definitions and resolved dev asset IDs
- **WHEN** the build applies and reads back the relationships
- **THEN** the Marketing Domain tag identifies the Adora Metric View and Genie Agent
- **AND** the Adora Page's Related Assets identify the Metric View and Agent, or an unsupported link is recorded as a gap
- **AND** the Agent's configured sources identify the Metric View and managed document Volume
- **AND** applying the same Git revision again preserves the relationships without duplicates

#### Scenario: Detect a relationship that has drifted

- **GIVEN** a recorded Git revision and a previously verified relationship
- **WHEN** a managed tag, Page link, or Agent source binding is missing or differs in dev
- **THEN** the comparison identifies the relationship and records the observed state and disposition

### Requirement: Scope the Agent and make KPI behavior explicit

The Metric View SHALL define distinct View Content and offline purchase measures and a single cost-per-offline-purchase measure. The Genie Agent SHALL use the scoped Adora Metric View, document ranking and date defaults or ask for clarification, and handle missing evidence without inferring campaign ownership or substituting View Content for leads or sales.

#### Scenario: Reconcile a cost across questions

- **GIVEN** a campaign and period with spend on both purchase and zero-purchase days
- **WHEN** the Metric View calculates cost per offline purchase for that slice
- **THEN** the measure uses total eligible spend and offline purchases from that same slice
- **AND** a reference check confirms consistent cost for the same campaign and period when the metric appears in Q4 and Q9

#### Scenario: Ask about campaign classification or ownership

- **WHEN** a benchmark question requires a campaign classification or marketing-arm responsibility
- **THEN** the evaluator checks the answer against the documented conventions or Page and records missing evidence
- **AND** the Agent asks for clarification or states the gap if ownership is unavailable

### Requirement: Demonstrate the Domain and Page REST lifecycle

Context Workbench SHALL version scripts and inputs for REST create, incremental update, and delete of the Marketing Domain and Pages. The demonstration SHALL exercise those operations on a disposable Domain and one Page in dev and capture before and after state and any manual dependency for each operation.

#### Scenario: Create, patch, and delete disposable dev assets

- **WHEN** the lifecycle demo runs
- **THEN** the evidence shows both objects created, a targeted edit on each with unrelated fields preserved, and both objects deleted
- **AND** the Page is deleted before its Domain

#### Scenario: A lifecycle operation requires ClickOps

- **WHEN** a Domain or Page update or delete requires a UI action
- **THEN** the readout identifies the operation, manual step, and evidence
- **AND** the team records a reassessment of the build approach before applying it to Auto Distribution

### Requirement: Verify Page management and business-user entitlements

For the POC, `MANAGE PAGES` SHALL be restricted to the data team and the effective rights of a representative business user SHALL be checked for the intended Marketing surface, Workday, and raw marketing data through Genie One.

#### Scenario: Inspect access as or for a representative business user

- **WHEN** the team checks effective grants and the Genie One surface
- **THEN** it records the Page management scope, confirms access to the intended Marketing context, and verifies that Workday and raw marketing tables are unavailable to the business user
- **AND** an unverified or exposed entitlement is recorded and routed to its owner without recording employee data as evidence

### Requirement: Compare three arms on the same ten questions

The POC SHALL preserve the December 3 Genie One baseline as Arm A and run the exact same ten questions in Arm B against the Genie Agent with the Metric View and Arm C against the Genie Agent with the Metric View plus Domain and Pages. The agreed set SHALL identify two or three institutional cases and use a shared answer key with documented scoring rules.

#### Scenario: Grade and report the comparison

- **GIVEN** the agreed questions and versioned answer key
- **WHEN** Arm A is graded and Arms B and C are run
- **THEN** the comparison reports questions run, number passed, pass rate, and per-question evidence by arm
- **AND** it records A's data-team permissions and conversation carryover, differences in surfaces, and any other conditions that affect comparability
- **AND** it reviews the cost discrepancy, missed Lexus Distribution spend, and Workday-backed ownership inference against the follow-up evidence

#### Scenario: Evaluate the contribution of Pages

- **WHEN** Arm C answers the institutional questions
- **THEN** the evidence shows whether the Agent retrieved and used the relevant Pages and how the institutional answers compare to B
- **AND** scoring tests routing and consistency against draft content and discloses that Marketing has yet to verify that content
- **AND** if institutional answers fail to improve, the team records a reassessment of the org-arm Page pattern before committing Auto Distribution to it

#### Scenario: Arm C is pending at the Friday check-in

- **WHEN** the Friday readout is due before Arm C can be run
- **THEN** the readout includes the agreed ten questions, identifies the institutional cases and the reason C is pending, and records actual results for completed work
- **AND** the full three-arm comparison stays open for follow-up

### Requirement: Report the Friday status and decisions

The DGTL-14738 Friday readout SHALL include a one-sentence headline, artifact status and build method, Domain and Page lifecycle evidence, benchmark status and findings, and next-week actions. It SHALL record a Marketing Page confirmation owner, BA promotion owner and timing, and target close date, or explicitly name the unresolved decision and follow-up contact.

#### Scenario: Review the readout at the check-in

- **WHEN** the team reviews the December 4 readout
- **THEN** every named asset and lifecycle operation has a status and evidence or an explicit gap
- **AND** provisional and ungraded results are identifiable
- **AND** remaining assets, the full benchmark, CorrDyn review, and the v3 update are tracked

### Requirement: Close the POC with a reviewed handoff

DGTL-14738 SHALL capture final asset and benchmark evidence, a CorrDyn build review, and revisions to *Implementing the Context Layer with Auto Distribution* v3 that reflect the build, manual steps, and lessons.

#### Scenario: Complete the Marketing POC handoff

- **WHEN** the outstanding assets and the full three-arm benchmark are complete, CorrDyn has reviewed the build, and the v3 build steps have been updated
- **THEN** the ticket records closure and links to the final results, open ownership and promotion decisions, and any required reassessment for Auto Distribution

### Requirement: Verify Domain batch behavior and Knowledge Page presentation

After the clean Adora rebuild, the pre-flight SHALL exercise the complete disposable Domain lifecycle, assess the supported batch creation interface, and verify how representative Knowledge Page Markdown renders and is retrieved in dev.

#### Scenario: Exercise Domain batch creation and retries

- **GIVEN** a verified single-item lifecycle baseline and disposable dev inputs
- **WHEN** the build tests a valid batch, replays the same input, and submits a batch containing an invalid item
- **THEN** the evidence records the interface, per-item outcomes, partial creation, duplicate behavior, and verified cleanup
- **AND** any unavailable native capability is recorded with the evidence and a separately identified workaround if tested

#### Scenario: Render and retrieve a draft Knowledge Page

- **WHEN** a draft Page fixture combines headings, lists, a table, a link, and an image
- **THEN** API readback and a workspace screenshot show the Markdown and image behavior
- **AND** a separate fresh owner conversation records whether the specific Knowledge Page was cited and which surface and visibility were tested

### Requirement: Evaluate Unity Catalog placement and Adora SQL examples

The pre-flight SHALL record a Unity Catalog layout recommendation and version independently validated SQL examples for the scoped Adora Agent.

#### Scenario: Compare asset placement and ownership

- **WHEN** the team compares a central context schema and a business-owned layout against DVAA standards and the existing inventory
- **THEN** a cross-domain example shows asset placement, ownership, grants, and edit rights in both layouts
- **AND** the recommendation records its rationale, open questions, and review status before migration

#### Scenario: Validate examples and a held-out attribution gap

- **GIVEN** a fixed November data cut and date window
- **WHEN** the team checks spend and CTR using independent SQL and runs a held-out campaign cost-per-lead probe
- **THEN** the results show numeric agreement or a discrepancy, and whether the Agent explains the missing campaign-level lead attribution
- **AND** the evidence records the Agent revision and distinguishes SQL accuracy from Page citation outcomes

### Requirement: Expand draft Marketing context and document reuse

The pre-flight SHALL extend the dev Marketing Domain with sourced draft Pages, prioritize Metric View candidates, and capture evidence that informs effort estimates and reuse across Servco and SPARK.

#### Scenario: Derive draft context and KPI candidates from existing documentation

- **GIVEN** authorized Marketing documentation in Notion and the recorded Adora rebuild evidence
- **WHEN** the team maps Marketing business areas, priorities, and explicit or implied KPIs
- **THEN** the dev Domain has sourced draft Pages for the documented areas and key priorities, with readback and approval status
- **AND** the candidate list records definition, grain, source, owner, and approval gaps, including proposed Adora coverage extensions

#### Scenario: Record effort and prepare reusable material

- **WHEN** the team exercises the relevant Context Workbench workflows during the rebuild and follow-up
- **THEN** the evidence records workflow outcomes and hands-on, blocked, and rework hours by stage, with assumptions for estimating another domain
- **AND** Git contains sanitized reusable templates and tests for the wider Servco and SPARK teams
