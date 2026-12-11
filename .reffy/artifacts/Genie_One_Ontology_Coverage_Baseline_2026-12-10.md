# Genie One Baseline: Ontology Coverage, Before Curated Context

**For:** Context layer case study (operational evidence) · DGTL-14611 · **Captured:** Dec 10, 2026 · **By:** Roberto Delgado
**Companion to:** `Adora_Genie_One_Baseline_2026-12-03.md` (answer quality). This artifact records usage; that one records accuracy. Read them together, but they come from different environments. The Adora baseline ran in the **dev workspace** via Sammy (Dev) on Dec 3. That was before the Marketing Domain, Adora Page, Metric View and Genie Agent were built that week, so it shows Genie One with no Marketing context. This artifact comes from the **BA (production) workspace** and describes business use. The two are complementary baselines, not a before-and-after pair.

![Genie One Discover › Ontology › All domains › Coverage, Dec 10, 2026](genie-one-ontology-coverage-2026-12-10.png)

## Setup

- **Surface:** Genie One › Discover › Ontology › All domains › Ontology Manager › **Coverage** panel (Detail tab).
- **Workspace:** BA, Servco's production workspace. The 2.1K conversations reflect business users, plus any data team activity in BA.
- **Scope:** all domains, last 30 days (Nov 10 – Dec 9, 2026). Not filtered by Domain or user group.
- **State of the context layer in BA at capture:** none of the Marketing POC assets are here; they exist only as drafts in dev (DGTL-14738). No Auto Distribution Domain, Pages or Metric Views exist yet. Sammy - v1 Auto Retail Sales instructions (incl. pacing) are live. Production is therefore close to "learned knowledge plus a few certified assets."
- **Method:** one screenshot, headline figures copied exactly from the UI; intermediate points read off the chart by eye.

**Caveats that affect how this baseline is read**

1. **The metric is undocumented.** Databricks' Genie Ontology docs do not describe the Coverage panel or define "needed the ontology" vs "used it" (checked Dec 10). Treat both as vendor-defined and subject to change. Ask the Databricks account team for definitions before this number goes on a leadership slide.
2. **"Needed" = 100% means it is not measuring intent.** Every conversation is counted as needing the ontology, so "needed" behaves as total conversation volume. The discriminating figure is **used ÷ conversations**. Proposed term: **ontology use rate** (new; not yet in the strategy doc).
3. **Used ≠ correct, and not used ≠ failed.** A conversation can draw on a snippet and still be wrong (see the Adora $26.76 vs ~$375 finding), or answer correctly straight from tables without the ontology. This panel cannot tell us answer quality; the three-arm benchmark does.
4. **Series shape is inferred.** The chart's last value equals the 30-day headline (2.1K), and its first value is ~700, not ~0. That fits a **trailing 30-day count** per day, not a daily count or a running total. Confirm with Databricks.
5. **Mostly business traffic, but not purely.** The panel is from BA, so dev testing (the Dec 3 Adora run, POC smoke tests) is excluded. Any data team use of Genie One in BA is still counted and can't be separated in this view. Also confirm with Databricks whether coverage is reported per workspace or for the whole account. Domains and Pages are account-scoped objects, so dev activity could in principle appear here.
6. **Chart reads are approximate** (±50 conversations). Only the Dec 9 headline is exact.

## Readings

| Date (approx.) | Conversations ("needed") | Used the ontology | Ontology use rate | Not used |
|---|---|---|---|---|
| Nov 10 | ~700 | ~520 | ~74% | ~180 |
| Nov 19 | ~1,000 | ~650 | ~65% | ~350 |
| Nov 28 | ~1,550 | ~850 | ~55% | ~700 |
| Dec 3 (after step-up) | ~1,950 | ~1,050 | ~54% | ~900 |
| **Dec 9 (UI headline)** | **2.1K (100%)** | **1.1K** | **52.5%** | **~1,000** |

Other signals on the page at capture:

- **Review queue: 24+** items awaiting review.
- Two visible step-ups in volume: around **Nov 24** (conversations up, use nearly flat) and around **Dec 3** (both up). Not yet annotated with causes.

## Summary of findings

| # | Finding | Evidence | What should move it |
|---|---|---|---|
| 1 | **Demand is outrunning curated context.** Volume roughly tripled; use roughly doubled. | Conversations ~700 → 2.1K; used ~520 → 1.1K; use rate ~74% → 52.5%; not-used ~180 → ~1,000. | Domains, Pages and Metric Views for the business areas generating the new volume (Auto Distribution first, Marketing POC promoted beyond dev). |
| 2 | **Half of conversations draw on no ontology context.** That is a reach gap, not proven unmet intent (caveats 2–3). | 52.5% use rate on Dec 9. | Same as above; confirm with per-Domain cuts which areas sit lowest. |
| 3 | **Growth arrives in steps, and use lags them.** New users or entry points bring questions the ontology does not cover yet. | Nov 24 step: conversations +~200, use ~flat. | Annotate steps against enablement sessions, Sammy connector rollouts and onboarding; build context ahead of rollouts, not after. |
| 4 | **A governance backlog already exists.** | Review queue 24+. | Assign data steward review per Domain; track queue count weekly. |

## How to state this to leadership

> In the last 30 days Genie One conversations roughly tripled to about 2,100. About half drew on our curated business context, down from about three-quarters a month ago. Usage is growing faster than the context behind it, and the context layer work is how we close that gap.

Avoid: "half of user intent goes unmet." The panel doesn't support that claim yet.

## Implications for the case study

- **Before state for the case study:** 52.5% ontology use rate on 2.1K conversations (trailing 30 days to Dec 9, 2026), in the BA workspace, with no Auto Distribution context and no Marketing context in production.
- **Keep environments matched.** Accuracy is measured in dev (Adora Arms A, B and C). Usage is measured in BA. A Domain's effect on usage only shows up after it is promoted to BA, so record the promotion date as an event in the weekly captures.
- **Pair usage with quality.** Report use rate next to benchmark pass rate (Adora Arms A/B/C; Auto Distribution once its questions exist). Use rate up while pass rate stays flat would mean the context is being retrieved but not helping.
- **Attribute by Domain.** The all-domains figure will move with volume mix. The case study needs per-Domain readings (Domains tab) before and after each Domain ships, or the effect of a single Domain is lost in the total.
- **Value cases stay separate.** Time-saved stories (e.g., pacing for Charles Lee) are the qualitative half; this panel is the quantitative half.

## Re-capture plan

- **Cadence:** weekly, Thursdays, plus immediately before and after any Domain, Page set or Metric View is promoted.
- **Record each time:** screenshot; headline conversations, used, use rate; review queue count; per-Domain use rate for Marketing and (once live) Auto Distribution; events in the window (rollouts, sessions, promotions).
- **Primary signals:** all-domains use rate stops falling, then rises, while volume grows; per-Domain use rate rises after that Domain's Pages and Metric Views ship; review queue stays bounded.
- **Reassess if:** a Domain ships and its own use rate does not move within four weekly captures. Check routing (Domain tags, Page links, Agent bindings) before adding more content.
- **Open asks:** Databricks account team to confirm (a) definitions of "needed" and "used", (b) series shape, (c) whether these figures can be exported or queried rather than screenshotted, and (d) whether data team identities can be filtered out.

## Propagation

- **Strategy doc (v9) › Quality and Evaluation › Operational evidence:** cite this as the first operational baseline; add "ontology use rate" if adopted.
- **Jira:** a story under DGTL-14611 for weekly coverage capture, or fold it into the existing evaluation feature.
- **Ledger:** record the term decision and the Dec 9 baseline value.
