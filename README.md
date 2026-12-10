# Context Workbench

Context Workbench is the Git repo for engineering Servco's context layer on Databricks: the Domains, Pages, Metric Views and Genie Agents that let agentic clients (Sammy, ChatGPT, Claude, Databricks Apps) answer questions about Servco's 360 tables correctly.

The repo does three jobs:

- **Build.** It is the source of truth for every context layer artifact, plus the bundles, jobs and API scripts that deploy them. Where Databricks has no code-based deployment path, the definition still lives here and is applied by hand, so nothing exists only in the UI.
- **Observe.** Benchmark results are recorded against each definition version, drift is checked between Git and what's deployed, and Page activity is read from the audit log.
- **Optimize.** Changes to instructions, example SQL and mappings are tested against the same benchmark expectations before they ship.

It adds one capability Databricks doesn't provide: **reviewing a change in business meaning.** A reviewer can see what changed, who approved it, which assets depend on it, and which benchmark answers should move.

## How meaning is governed

- **The Metric View is the executable authority.** A KPI is defined once, in a Metric View. The workbench records which version was approved and detects drift; it never keeps a second copy of the formula.
- **Approval history.** Each definition version is an append-only record with its effective date, approver, reason and authorizing policy. Superseded versions are kept, so the meaning behind a past report or answer can be reconstructed.
- **Relationships.** Context Workbench versions and verifies how the assets work together. A definition's bindings identify the Metric View, Pages, and Genie Agent that implement or explain it. The build also records Domain membership, Page related assets and sources, and the Agent's configured sources so a rebuild preserves those connections.
- **Benchmarks don't change meaning.** A better benchmark score can justify clearer instructions or a better mapping. Changing what a term means requires a decision from its business owner.
- **Separate tracking.** JSM tracks the work; the workbench records the meaning decision.

## Example: a change to sales pace

The approved definition of new-car sales pace counts completed new-vehicle sales through yesterday, dated by `sale_date` in Hawaii time, with a calendar-day projection to month end.

Suppose the business proposes switching to selling days so that dealership closures don't distort pace. The workbench shows the Metric View, Pages and Genie Agent examples bound to the definition. It records the expected answers under both versions before any benchmark runs, including a store that closed for part of the month. The owner approves or rejects the change, and the approval is recorded with its effective date.

## Reuse, not rebuild

The build starts from existing Databricks accelerators rather than custom code:

- [Genie Agent CI/CD example](https://github.com/databricks-solutions/databricks-blogposts/tree/main/2026-08-genie-agent-cicd) for versioning and deployment
- [AI/BI Design-First Accelerator](https://github.com/databricks-solutions/databricks-aibi-design-first-accelerator) for generating assets from a KPI spec
- [Genie Ontology Readiness](https://github.com/databricks-solutions/genie-ontology-readiness) for assessing the workspace
- Native Genie Agent benchmarks for evaluation

No custom application is built until the pilots show a gap these can't close. Each workbench capability is a gap-filler: when Databricks ships it natively, we move to the native feature and delete ours.

| Workbench capability | Remove it when Databricks provides |
| --- | --- |
| Approval history | Versioned, approvable definitions in Unity Catalog (for example, Page or Metric View certification with history) |
| Drift checks | Native comparison of Git and deployed state for Metric Views, Pages and Genie Agents |
| Bindings | Native lineage from a Page or definition to the assets that implement it |

## Current phase

1. **Phase 1: Adora marketing proof of concept.** One Domain, one or two Metric Views, one Genie Agent with an attached volume, and a handful of Pages. This phase tests the build method. It's done when the artifacts and their intended relationships rebuild from Git in dev, relationship readback and benchmark results are recorded, and CorrDyn has reviewed the build.
2. **Phase 2: Auto Distribution.** Floorplan days first, then landed cost.
3. **Later.** Automated change proposals from daily scans of Databricks assets.

The full plan is in *Implementing the Context Layer with Auto Distribution* (v3, Nov 25, 2026).

## Ownership

Roberto Delgado owns discovery and engineering in Phase 1. CorrDyn owns the primary tables. Data stewards in each business area take over confirming meaning in later phases, once earlier phases show the method works. MANAGE PAGES on each Domain is limited to the data team.

## Repository layout

The current build lives under `domains/marketing/`. It is a concrete example for future domains, not a required layout for work that has not been implemented yet.

```text
.agents/skills/               Repository-local engineering procedures
.reffy/                       Design notes, planning, and build evidence
domains/
  marketing/                  Adora Marketing proof of concept
    domain/                   Databricks Domain definition and governed tag binding
    pages/                    Markdown sources for Databricks Pages
    metric_views/             Canonical Metric View YAML; render SQL for deployment
    sources/                  Upstream source-view SQL
    validation/               Read-only SQL to reconcile deployed results
    genie_agents/             Genie Agent configuration
    volumes/                  Agent document sources and retrieval evidence
    benchmarks/               Questions and independent expected answers
    deploy/                   Renderers, build scripts, and target bindings
```

See the [Marketing build order](domains/marketing/README.md#build-order) for how those artifacts fit together and the [deployment skill](.agents/skills/cw-deploy-context/SKILL.md) for the author, render, deploy, and validate workflow.

## Terms

- *Context Workbench* is this repo. It is not Databricks' Genie Workbench app, which it uses for evaluating Genie Agents.
- *Genie Ontology* refers to the Databricks feature. The thing this repo builds is the context layer.
