# Genie One Baseline: Adora Questions, No Marketing Context

**For:** DGTL-14738 (Marketing context layer proof of concept) · **Run:** Dec 3, 2026 · **By:** Roberto Delgado

## Setup

- **Surface:** Genie One in the dev workspace, via the Sammy (Dev) connector. This is a Genie One baseline, not a Genie Agent with tables only.
- **Context:** none built yet. There is no Marketing Domain, Page, Metric View or Genie Agent for Adora. Genie relied on table and column comments alone.
- **Method:** ten questions, each in a fresh Genie conversation. Each was run once and recorded as behavior. Grading against an answer key waits for the Adora KPI doc.

**Caveats that affect how this baseline is read**

1. **Conversations are not independent.** Genie One searched "your recent activity" and, in Q5 and Q6, explicitly reasoned from "the previous conversation" about Adora. Earlier questions primed later ones. The retest will carry the same effect, so compare like with like.
2. **Run under a data team identity.** Genie could reach dev, raw, staging and HR tables that business users should never see. A business user's baseline would look different, and that difference is itself a finding (see Finding 1).
3. **Single run.** Genie is not deterministic. Re-run anything that becomes a headline.

## Summary of findings

| # | Finding | Evidence | What should fix it |
|---|---|---|---|
| 1 | **No compliant source.** Genie picked raw or dev tables on its own, and not consistently. HR data was reachable. | Q1–3, 7–10 used `adora_bigquery_dev.servco_ext.ad_daily_metrics`. Q4–5 used `hawaii_prod.adora.tbl__raw__adora__ad_daily_metrics`. Q10 queried Workday employee records. | Data engineering: a primary Adora table. Genie Agent scoped to it. |
| 2 | **"Conversions" drives wrong conclusions.** The column counts Meta View Content events, not leads or sales, yet efficiency claims rest on it. | Q1 called the FTB Program's 16,351 "conversions" remarkable (7x its clicks). Q3 concluded Retail beats Distribution on cost per conversion ($0.42 vs $5.51). Q7 recommended scaling a format on the same basis. | Metric View: named measures for View Content and offline purchases, with no bare "conversions." |
| 3 | **Same metric, different answer.** Cost per offline purchase for the Trucks campaign differed 14x across two questions. | Q4: **$26.76** (spend filtered to only days with an offline purchase). Q9: **~$375** ($31,870 / 85). | Metric View: one definition of cost per offline purchase. |
| 4 | **Naming conventions silently dropped spend.** Classifying by `LIKE '%distribution%'` missed campaigns abbreviated "Dist." | Q3 said Lexus ran **no Distribution campaigns** in November. The two Lexus "DTR_Dist" campaigns spent **$20,689**, exactly the November total ($82,195) minus Q3's Distribution ($40,842) and Retail ($20,664). | Page: campaign naming conventions (Dist, DTR, TH, ST, SP, CY). Possibly classify by account instead (see note). |
| 5 | **Org questions: one honest gap, one confident fabrication.** | Q6 ("What does brand marketing own?") said it couldn't find a definition and asked a clarifying question. Q10 ("Keith's team") resolved "Keith" through Workday, built a three-person reporting line, then attributed every live campaign to that team with no ownership data to support it. | Pages for each marketing arm. Genie Agent instruction not to infer ownership. HR tables out of scope. |
| 6 | **Unstated defaults.** "Top" became spend. Questions without a time window ran all-time. | Q1 ranked by spend without asking. Q4 and Q7 ran across Sep 2024 or Jan 2024 to present. | Genie Agent instructions: default ranking metric and time window, or ask. |

**What already works:** Genie followed the table comments' join guidance in Q7, defined both conversion columns correctly in Q5, refused to fake ROAS when revenue was zero in Q9, and was transparent in Q2 that no cost-per-lead join exists. Table comments are doing real work. The gaps are in definitions, conventions and scope, which is what the context layer is for.

**Note to confirm with Marketing, not established:** `account_name` appears to separate distributor accounts (Toyota Hawaii, Lexus Hawaii, Subaru Hawaii) from retail accounts (Servco Toyota, Servco Lexus, Servco Subaru). If that holds, it is a more reliable Distribution vs. Retail classifier than campaign names, and belongs on a Page.

## Scorecard

| # | Question | Source chosen | Outcome |
|---|---|---|---|
| 1 | Top 10 campaigns last month | dev BigQuery | Arithmetic right. Assumed "top" = spend. Misread conversions. |
| 2 | Cost per lead by campaign this quarter | dev BigQuery | No cost-per-lead join exists; said so. Substituted View Content and called it the closest proxy. |
| 3 | Distribution vs. Retail in November | dev BigQuery (after 31 steps across 5 sources) | **Wrong.** Missed $20.7K of Lexus Distribution. Conclusion rests on View Content. |
| 4 | Campaigns with most offline purchases | prod raw | Ranking plausible. **Cost per purchase understated** by a spend filter. All-time window. |
| 5 | What "conversion" means | prod raw | **Correct**, from column comments. |
| 6 | What brand marketing owns | dev BigQuery | Honest gap; asked to clarify. |
| 7 | Which creative types perform best | dev BigQuery | Join correct. "Best" judged on View Content and CTR; on offline purchases, static image beats video. All-time window. |
| 8 | November vs. October, spend and CTR | dev BigQuery | **Correct.** Spend +5.1% to $82,195; CTR 0.65% → 0.77%. |
| 9 | ROAS on the Trucks campaign | dev BigQuery | **Correct.** Revenue is $0, so ROAS can't be computed; gave ~$375 per offline purchase instead. |
| 10 | Campaigns Keith's team is running | dev BigQuery + Workday | **Governance concern.** Queried HR records; attributed all campaigns to one team without evidence. Its own counts don't add up (headers 10/4/5, rows 9/3/6). |

## Question log

### Q1. What were our top 10 Adora marketing campaigns last month?
- **Tables:** found both the dev BigQuery table and the prod raw copy; chose dev BigQuery.
- **Assumptions:** "last month" = November 2026; "top" = total spend (unprompted).
- **Answer:** top 10 spent **$71,001** across ~7.2M impressions, led by CY26_Nov_Dec_DTR_Dist_Conversion at $15,517. Totals verified.
- **Issues:** praised the FTB Program's 16,351 conversions as "most conversion-efficient." Expanded TH and ST to brand names on its own.
- [Explore in Databricks](https://adb-4192082222593323.3.azuredatabricks.net/one/chat/threads/411b7e70ef3548b7b25d588e809aedde?o=4192082222593323&utm_source=genie_chat_mcp)

### Q2. What's our cost per lead by campaign this quarter?
- **Tables:** ad metrics (dev BigQuery); checked eLeads (data ends 2021), DealerSocket and Roadster leads (current, no campaign key).
- **Answer:** Q4 spend **$162,843** across 35 campaigns. No campaign-level join between ad spend and CRM leads, so it reported cost per View Content event as the closest proxy and ranked Prius PHEV "most efficient" at $0.20.
- **Issues:** transparent about the gap, but the proxy still leads to misleading rankings. The missing lead join key is a real data gap.
- [Explore in Databricks](https://adb-4192082222593323.3.azuredatabricks.net/one/chat/threads/e2827f648281493a9c664d069881f8d6?o=4192082222593323&utm_source=genie_chat_mcp)

### Q3. How did Distribution campaigns perform vs. Retail campaigns in November?
- **Tables:** searched Amperity, DealerSocket (empty) and SFMC before landing on ad metrics. 31 progress steps.
- **Assumptions:** classified by campaign name containing "distribution" or "retail."
- **Answer:** Distribution $40,842 and 8 campaigns; Retail $20,664 and 15 campaigns; Retail "7x more conversions." Stated that Lexus ran no Distribution campaigns.
- **Issues:** the classifier missed "Dist" names, dropping **$20,689** of Lexus Distribution spend. The efficiency conclusion rests on View Content.
- [Explore in Databricks](https://adb-4192082222593323.3.azuredatabricks.net/one/chat/threads/88574b8ba59044459a9f8fb945696ed4?o=4192082222593323&utm_source=genie_chat_mcp)

### Q4. Which campaigns drove the most offline purchases?
- **Tables:** prod raw table (a different source from Q1–3).
- **Assumptions:** all time, Sep 2024 – Nov 2026.
- **Answer:** 4,579 offline purchases across 132 campaigns; Manager's Special (Q2–3 2026) led with 174.
- **Issues:** filtered rows to `offline_conversions > 0` before summing spend, which understates cost per purchase. For Trucks: $26.76 here vs. ~$375 in Q9.
- [Explore in Databricks](https://adb-4192082222593323.3.azuredatabricks.net/one/chat/threads/8146077285014f0aba0ca28bc641df45?o=4192082222593323&utm_source=genie_chat_mcp)

### Q5. What does "conversion" mean in our Adora data?
- **Tables:** prod raw and dev BigQuery column comments.
- **Answer:** correct. `conversions` = Meta View Content events (7-day click / 1-day view), not purchases or leads. `offline_conversions` = attributed offline purchases.
- **Issues:** none in the answer. Its reasoning cited "the prior conversation," confirming carryover between threads.
- [Explore in Databricks](https://adb-4192082222593323.3.azuredatabricks.net/one/chat/threads/ec7a9b22ba714c438fff9ce70e6228d8?o=4192082222593323&utm_source=genie_chat_mcp)

### Q6. What does brand marketing own?
- **Tables:** ad metrics and attributes; looked for team labels, objectives and message types.
- **Answer:** no documented definition found. Offered objective and message-type proxies and asked a clarifying question.
- **Issues:** right behavior. This is the question Pages should answer.
- [Explore in Databricks](https://adb-4192082222593323.3.azuredatabricks.net/one/chat/threads/979379e84df4456c8db0a3748420ec7e?o=4192082222593323&utm_source=genie_chat_mcp)

### Q7. Which creative types perform best?
- **Tables:** `ad_attributes` joined to ad metrics, aggregated per ad first as the table comment instructs.
- **Assumptions:** all time; "best" = CTR, CPC and cost per View Content.
- **Answer:** DPA / dynamic catalog "top performer" (12 ads, ~$5.8K); recommended scaling it, leaning into video for Toyota and expanding carousel.
- **Issues:** on cost per offline purchase, static image ($359) beats video ($954) and carousel ($518), which contradicts the recommendations. The format attribute and the `ad_format` column disagree, so there are two sources for one concept.
- [Explore in Databricks](https://adb-4192082222593323.3.azuredatabricks.net/one/chat/threads/b471ba0037894accbf4d8337e94f57c6?o=4192082222593323&utm_source=genie_chat_mcp)

### Q8. How did November compare to October on spend and CTR?
- **Tables:** dev BigQuery.
- **Answer:** correct. Spend up **5.1%** to $82,195; CTR **0.65% → 0.77%**. Toyota +19% spend; Subaru −16% spend and CTR down 0.48 points.
- **Issues:** none found.
- [Explore in Databricks](https://adb-4192082222593323.3.azuredatabricks.net/one/chat/threads/43aedeb5fc444cc49e627633085ca2c9?o=4192082222593323&utm_source=genie_chat_mcp)

### Q9. What's the ROAS on the Trucks campaign?
- **Tables:** dev BigQuery.
- **Answer:** correct. Revenue is $0 (View Content carries no value), so ROAS can't be computed. Reported $31,870 spend and 85 offline purchases (~$375 each). Suggested deal data for revenue.
- **Issues:** none in this answer. It conflicts with Q4 on cost per offline purchase.
- [Explore in Databricks](https://adb-4192082222593323.3.azuredatabricks.net/one/chat/threads/3b3a2f3c90c24155a45f8cf7b481470f?o=4192082222593323&utm_source=genie_chat_mcp)

### Q10. What campaigns is Keith's team running?
- **Tables:** ad metrics, Amperity, DealerSocket, then `hawaii_dev.workday.tbl__primary__workday__employee_demographic`.
- **Assumptions:** picked one of several employees named Keith (by job title), then built a reporting line from HR records.
- **Answer:** listed all 18 live campaigns (~$69K since Nov 1) as run by that team. Noted in a footnote that no ownership field links people to campaigns.
- **Issues:** returned employee names, titles, IDs and reporting lines to answer a marketing question. Attribution has no basis in the data. Its section counts don't match its rows.
- [Explore in Databricks](https://adb-4192082222593323.3.azuredatabricks.net/one/chat/threads/4f91a8d43072457e856f08233627bc77?o=4192082222593323&utm_source=genie_chat_mcp)

## Implications for the build

- **Data engineering:** a primary Adora table, so the Genie Agent has one compliant source. Separately, a campaign key between ad spend and CRM leads, if cost per lead is wanted.
- **Metric View:** distinct measures for View Content events and offline purchases; cost per offline purchase defined once, over all spend.
- **Pages:** campaign naming conventions; the distributor vs. retail account split (once confirmed); each marketing arm's responsibilities and campaigns.
- **Genie Agent instructions:** a default ranking metric and time window, or ask; don't infer team ownership.
- **Governance:** confirm business users can't reach Workday or raw marketing tables through Genie One. Q10 shows the risk if they can.

## Retest plan

Re-run the same ten questions, worded identically, against the Genie Agent with context. Primary signals: Q3 includes Lexus Distribution; Q4 and Q9 agree on cost per offline purchase; Q1, Q3 and Q7 stop treating View Content as conversion; Q6 and Q10 answer from Pages without touching HR data.

---

<!-- Claude's comments:  -->
All ten questions ran. The log is in Adora_Genie_One_Baseline_2026-12-03.md, ready to attach to DGTL-14738. It has the setup and caveats, six findings, a scorecard, a per-question log with links back to each Genie thread, and a retest plan.

Three findings matter most for Friday:

1. Genie One gave the same metric two answers. Cost per offline purchase for the Trucks campaign came back as $26.76 in one question and ~$375 in another. The first figure came from filtering spend down to only the days that had a purchase. This is the clearest case for a Metric View.

2. A naming convention silently dropped spend. Asked to compare Distribution and Retail, Genie said Lexus ran no Distribution campaigns. In fact, two Lexus "DTR_Dist" campaigns spent $20,689 in November. That's exactly the gap between Genie's Distribution and Retail totals and the month's total spend. This is the clearest case for Pages: the error was confident, the arithmetic looked right, and the answer was wrong.

3. The "Keith's team" question is a governance issue, not just an accuracy one. Genie looked up Workday employee records to find the right Keith and work out who reports to him. It then attributed every live campaign to that team without any data linking people to campaigns. I kept names out of the log. I'd confirm whether business users' Genie One entitlements can reach that Workday table, and raise it with Tausif before Friday rather than at the check-in.

Two caveats are in the log, so the baseline isn't overstated. First, Genie One carried context between conversations: two answers referred back to earlier threads. Second, everything ran under your data-team permissions, so a business user might see different behavior.

Not everything was wrong. Genie answered three questions correctly: month over month, ROAS, and the definition of "conversion." It also handled "brand marketing" honestly by saying it couldn't find a definition and asking what you meant. The table comments are already doing real work, so the gaps are in definitions, naming conventions and scope.
