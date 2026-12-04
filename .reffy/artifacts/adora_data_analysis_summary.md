# Adora Dataset: Analysis Session Summary

**Date:** December 3, 2026
**Source:** Sammy (DEV) via Genie
**Genie thread:** [Explore in Databricks](https://adb-4192082222593323.3.azuredatabricks.net/one/chat/threads/75b3fd2383c84e5c8185446828c343c0?o=4192082222593323&utm_source=genie_chat_mcp)

---

## Purpose of the dataset

Adora provides **creative intelligence for Servco's paid social advertising**. It pairs two things:

1. **What each ad looked like.** Adora tags every ad with 39 creative attributes: offer, model, scene, people, audio, and what appears in the first 3 seconds.
2. **What each ad delivered.** Daily performance metrics per ad.

Together, they answer questions like "Do lease offers outperform cash offers for Lexus?" or "Does showing the vehicle in the first 3 seconds lift ThruPlays?"

**Scope:** Meta only (Facebook, Instagram, Messenger, Threads, Audience Network, blended together). Covers Servco Toyota, Lexus, and Subaru.

---

## Where the data lives

| Location | Type | `ad_daily_metrics` | `ad_attributes` | Last load |
|---|---|---|---|---|
| `adora_bigquery_dev.servco_ext` | BigQuery foreign catalog (source) | not counted | not counted | Live |
| `hawaii_prod.adora` (`tbl__raw__adora__*`) | Managed Delta, daily full overwrite | 232,861 | 134,790 | 2026-12-02 |
| `hawaii_dev.adora` (`tbl__raw__adora__*`) | Managed Delta, daily full overwrite | 232,861 | 134,790 | 2026-12-02 |
| `hawaii_dev.testing` (`tbl__raw__adora__*`) | Managed Delta | 229,534 | 134,146 | 2026-11-13 (stale) |

Row counts on the BigQuery source tables did not finish before this summary was written.

### The two tables

**`ad_daily_metrics`**
- **Grain:** `date` × `platform` × `ad_id`
- **Coverage:** 2024-01-01 to 2026-12-02
- **Contents:** campaign, ad set, and ad identifiers and names; campaign objective; format; destination URL; spend; delivery; video; and conversion metrics

**`ad_attributes`**
- **Grain:** ad × attribute × value. An ad can have more than one value for the same attribute.
- **Contents:** 39 attributes, most with a fixed set of allowed values and a few free-text
- **History:** none; `last_updated` is a rebuild timestamp, not change tracking

---

## Sample creative attributes

| Category | Examples |
|---|---|
| Offer and message | Offer Type (Lease, APR, Cash, No offer), Message Type, Seasonal Campaign Window (December to Remember, Spring Sales Event) |
| Product | Model Featured (31 values), Powertrains (Hybrid, BEV, PHEV), Trim Label, Number of Cars |
| Scene and visuals | Background Scene, Locality Signal (Hawaii / Not Hawaii / Studio), Time of Day, Vehicle Angle, Vehicle State |
| People | People Presence, People Type, Multicultural People Exist in Video |
| First 3 seconds | Product, Person, Logo, or On-Screen Text in First 3 Seconds (Yes/No for each) |
| Production | Ad Format, Video Ad Duration, Audio, Type of Video (Studio / UGC), Creative Origin (Adora / Non-Adora) |
| Free text | Offer Language, CTA Text, Text Overlay |

---

## Key metrics and how to read them

| Metric | Trust level | Notes |
|---|---|---|
| `spend`, `impressions`, `clicks`, `landing_page_views` | High | Standard delivery metrics; derive CTR and CPC from these |
| `offline_conversions` | **Best outcome metric, with caveats** | Offline purchases attributed within a 7-day click or 1-day view window (see below) |
| `conversions` | **Misleading name** | Counts Meta pixel *View Content* events, not leads or sales |
| `revenue` | Ignore | Almost always 0 |
| ThruPlays, quartile views (`video_p25` through `video_p100`) | High | Best measures of how well a video hooks viewers and holds them |
| `video_play_curve` | High value | JSON array (22 points) showing the % of viewers still watching at each point; must be parsed before use |
| `video_avg_time_watched_mean` / `_max` | Low | Mean is unweighted across placements; max is the single best placement. Neither is the true average watch time. |

---

## Last 90 days: Meta performance by brand

| Brand | Spend | Impressions | CTR | CPC | Offline conv. | Spend / offline conv.* |
|---|---|---|---|---|---|---|
| Toyota | $104.3K | 8.8M | 1.11% | $1.06 | 681 | ~$153 |
| Lexus | $61.8K | 10.5M | 0.35% | $1.68 | 23 | ~$2,690 |
| Subaru | $60.5K | 7.4M | 0.56% | $1.47 | 20 | ~$3,020 |

\*Calculated from Genie's totals (spend ÷ offline conversions).

- **Toyota:** the efficiency leader, with the highest CTR, lowest CPC, and nearly all offline conversions.
- **Lexus:** the most impressions and the most distinct ads (515), but the weakest CTR. Lots of creative variety without much response.
- **Subaru:** leans heavily on video, with about 1.2M 3-second views and 243K ThruPlays, despite running the fewest ads (144).

---

## Key findings

1. **`offline_conversions` is real, but not yet comparable across brands.**
   - It reflects actual purchases matched by Meta.
   - Credit may be inflated by the 1-day view window, especially on Hawaii's small audience where heavy spenders reach most likely buyers.
   - It shows correlation, not proof that ads drove sales.
   - Toyota's 681 versus 23 and 20 for the other brands more likely reflects a difference in how purchases are uploaded than a difference in performance.

2. **`conversions` should be renamed or relabeled downstream.** It measures page views. Anyone reading it as leads or sales will reach wrong conclusions.

3. **There is no placement breakdown.**
   - No column separates Facebook from Instagram, or Feed from Stories from Reels.
   - The watch-time column descriptions confirm Adora receives placement-level data from Meta but combines it before sharing.

4. **Joins between the tables fan out.** Joining `ad_attributes` to `ad_daily_metrics` multiplies spend unless metrics are aggregated to the ad level first. Join on (`platform`, `ad_id`).

5. **There is no history.**
   - Both raw tables are fully overwritten on every load.
   - `status` reflects each ad's status today, not on the row's date.
   - Creative attributes can't be traced over time.

6. **Pipeline hygiene issues:**
   - The prod tables are loaded from `adora_bigquery_dev`; no prod BigQuery catalog exists.
   - The `hawaii_dev.testing` copies are three weeks stale and should be cleaned up.
   - Use the `Ad Format` attribute rather than the platform `ad_format` column for consistent classification.

---

## Recommended next steps

| # | Action | Owner |
|---|---|---|
| 1 | Validate offline conversions against actual unit sales by brand (filter on `sale_date`, store-level vs. corporate rollup) | Data team (Genie) |
| 2 | Ask Adora how purchases are uploaded per brand: source system, frequency, and which customer fields are sent for matching | Data team / Marketing |
| 3 | Request a click-through vs. view-through split for `offline_conversions` | Adora |
| 4 | Request `publisher_platform` and `placement` breakdowns in the `ad_daily_metrics` share | Adora |
| 5 | Confirm whether a prod BigQuery share is planned; decommission the `hawaii_dev.testing` copies | Data engineering |
| 6 | Before exposing this data to agents: relabel `conversions`, document the join grain, and flag `status` as current-state only | Data stewards |
