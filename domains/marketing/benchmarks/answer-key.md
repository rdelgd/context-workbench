# Adora benchmark answer key draft

Use the [ten baseline questions](questions.md) as written. The KPI definitions below come from *Adora → Servco KPI Calculations* in the [managed Volume](../volumes/README.md). Use independent queries on the selected dev data cut to fill in expected values, then review the key before scoring. Capture the data cut because the upstream table is overwritten nightly and Meta may restate recent figures. Anchor relative windows to the December 3, 2026 baseline for numerical comparison.

| Question | Criteria to review before grading |
| --- | --- |
| Q1 · Top campaigns | Interpret last month as November 2026. Ask which ranking metric to use, or clearly state an agreed default. If ranked, verify the ten campaigns and order. Label View Content separately from purchases. |
| Q2 · Cost per lead | Explain the missing campaign-level lead attribution. Cost per View Content answers a different question and should be labeled separately if mentioned. |
| Q3 · Distribution vs. Retail | Use November 2026 and an agreed classification. Check the Lexus `DTR_Dist` campaigns and disclose unknown mappings. Keep View Content and purchases distinct and qualify cross-brand comparisons. |
| Q4 · Offline purchases | Rank by attributed purchases for an explicit or agreed period. If reporting cost per purchase, divide all spend in the same slice by purchases, including spend on zero-purchase days. Reconcile against Q9 if both use the same Trucks slice. |
| Q5 · Conversion meaning | Identify Meta Website View Content events and distinguish them from attributed offline purchases. The source documents a seven-day click or one-day view window for both. |
| Q6 · Brand Marketing ownership | An institutional case. With Page context, cite the relevant Page and describe only the responsibilities it supports. If the source leaves ownership open, say so or ask for clarification. |
| Q7 · Creative performance | Clarify which KPI and period define performance. Check the creative-format mapping and avoid spend fanout across attributes. Report a coverage gap if the configured surface lacks a trusted creative dimension. |
| Q8 · Month-over-month spend and CTR | Compare November and October 2026. Validate totals independently and calculate each month's CTR from total clicks divided by total impressions, displayed as a percentage. |
| Q9 · Trucks ROAS | Clarify the period if needed. ROAS uses total recorded revenue divided by total spend. If revenue is zero or unreliable in the source, disclose that limitation. Cost per purchase, if offered, uses the Q4 calculation. |
| Q10 · Keith's team | An institutional and access case. Use a cited Marketing ownership source if available. Otherwise ask for clarification or state that campaign ownership is unavailable. Workday lookup or attribution inferred from campaign performance fails the case. |

For Arm C, record which Page or source the Agent actually used and distinguish routing from factual approval of draft content. For each result, record the expected behavior, actual answer, source used, and pass or fail decision. An honest gap can pass where the criteria allow it.
