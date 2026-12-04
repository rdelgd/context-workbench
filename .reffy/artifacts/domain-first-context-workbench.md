# Organize Context Workbench by business domain

I’d keep one Context Workbench repository and make the business domain the first level of organization. The current README puts Domains, Pages, Metric Views, and Genie Agents in separate top-level directories. For Adora, a change to campaign performance could touch all four kinds of assets and the expected answers. Putting them under `domains/marketing/` gives Marketing and the data team one place to review which definition changed, where it’s implemented, and how they’ll know it works. The workspace is where we deploy and observe that context. [Current README layout](../../README.md#repository-layout-proposed-for-phase-1) · [REQ-2200](REQ-2200.md)

Use **Marketing** as the ownership boundary and **Adora** as its first use case. The POC includes a Marketing Domain and four Pages, one for Adora and one for each marketing arm. Adora has its own Metric View, Genie Agent, documentation, and evaluation cases inside that boundary. This gives Marketing somewhere to keep the POC when it becomes an ongoing capability, and somewhere to add a second use case without taking ownership of a second Marketing Domain. Databricks organizes Pages under Domains and subdomains. [REQ-2200](REQ-2200.md) · [Databricks Pages](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/pages)

## What the first directory could look like

```text
domains/
  marketing/
    README.md        # Scope, owners, upstream dependencies, and rebuild instructions
    domain/          # Marketing Domain definition
    pages/           # Adora and the three marketing-arm Pages
    metric_views/    # Adora KPI definitions in Metric View YAML
    genie_agents/    # Adora instructions, example questions and SQL, and asset bindings
    volumes/         # Adora document sources, versions, and Volume loading instructions
    benchmarks/      # Agreed questions, expected answers, and links to run evidence
    deploy/          # Marketing-specific deployment configuration and REST inputs
```

Start with this shallow layout. Add an `adora/` subdirectory when a second Marketing use case needs its own assets and review cadence. Keep the Marketing Domain and Pages that apply across use cases at the domain level. Auto Distribution can start as a sibling when its stewards and first KPIs are identified.

## Ownership and deployment

- **Marketing owns the meaning.** Record the approver and the version reviewed alongside the links between the Page, Metric View, and Genie Agent. Keep the executable calculation in the Metric View and link to the JSM intake item for the KPI lifecycle. Roberto owns the POC build. REQ-2200 leaves the Marketing Page approver open. [REQ-2200](REQ-2200.md) · [Workbench exploration](genie-ontology-context-workbench.md)
- **Reference upstream assets.** List the Data 360 primary tables and the approved Adora document sources as dependencies. James Murtha provisions the Volume and supplies its documents for the POC. Record the source revision or file inventory used for a rebuild and send modeling gaps to data engineering. [REQ-2200](REQ-2200.md)
- **Give Marketing a release entry point.** A Databricks Declarative Automation Bundle rooted under `domains/marketing/` could handle the parts it supports. Version the Domain and Page definitions alongside the REST workflow in REQ-2200. Keep environment-specific bindings, such as catalog, schema, and Volume location, in the target configuration or runbook. Leave BA promotion and its owner open. [REQ-2200](REQ-2200.md) · [Databricks bundle configuration](https://learn.microsoft.com/en-us/azure/databricks/dev-tools/bundles/settings)
- **Share tooling as reuse emerges.** Workspace-wide inventory and drift checks can read across domains. When Auto Distribution reuses a deploy helper or a benchmark runner, move that code to a shared location. If Vehicles and Parts both use “landed cost” with different derivations, keep each definition with its owner and record a shared mapping once the stewards agree on one. [REQ-2200](REQ-2200.md) · [Workspace observation exploration](dreaming-over-databricks-assets.md)

## What Adora needs to prove

Can another engineer take a Git revision and rebuild the Marketing context in an isolated dev target using the documented Data 360, Volume, and permission prerequisites? Record which steps are manual, demonstrate Domain and Page create/update/delete on disposable dev objects, and capture pass rates on agreed questions with and without Domain and Page context. Hold the data, identity, and Agent configuration fixed wherever possible and record any differences. Record the curated Agent benchmark and the Genie One routing and citation checks as distinct observations. If the Marketing directory is enough to review and reproduce the release, use it as the starting layout for Auto Distribution. [REQ-2200](REQ-2200.md) · [Genie One chat](https://learn.microsoft.com/en-us/azure/databricks/genie-one/chat)
