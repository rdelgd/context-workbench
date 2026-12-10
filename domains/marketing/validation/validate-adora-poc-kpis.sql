WITH expected AS (
  SELECT
    campaign_id,
    SUM(spend) / NULLIF(SUM(offline_conversions), 0) AS expected_cost,
    COUNT_IF(offline_conversions = 0 AND spend > 0) AS zero_purchase_spend_rows,
    TRUE AS has_source_row
  FROM hawaii_dev.adora.adora_poc_daily_metrics
  WHERE date >= DATE '2026-11-01' AND date < DATE '2026-12-01'
  GROUP BY campaign_id
),
actual AS (
  SELECT campaign_id, MEASURE(cost_per_offline_purchase) AS actual_cost, TRUE AS has_metric_row
  FROM hawaii_dev.adora.adora_poc_kpis
  WHERE activity_date >= DATE '2026-11-01' AND activity_date < DATE '2026-12-01'
  GROUP BY campaign_id
)
SELECT
  COUNT(*) AS campaigns_checked,
  COUNT_IF(expected_cost IS NOT NULL AND zero_purchase_spend_rows > 0)
    AS campaigns_with_spend_on_zero_purchase_days,
  COUNT_IF(expected_cost IS NULL) AS campaigns_without_purchase_cost,
  COUNT_IF(
    has_source_row IS NULL OR has_metric_row IS NULL
    OR (expected_cost IS NULL) <> (actual_cost IS NULL)
    OR ABS(expected_cost - actual_cost) > 0.000001
  ) AS cost_mismatches
FROM expected
FULL JOIN actual ON expected.campaign_id <=> actual.campaign_id;
