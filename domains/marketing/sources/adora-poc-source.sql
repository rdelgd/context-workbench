CREATE OR REPLACE VIEW hawaii_dev.adora.adora_poc_daily_metrics
COMMENT 'Provisional, dev-only Adora source for DGTL-14738. The upstream raw table is refreshed by ingestion.'
AS
SELECT
  date,
  platform,
  ad_id,
  campaign_id,
  campaign_name,
  account_name,
  spend,
  impressions,
  clicks,
  conversions,
  offline_conversions
FROM hawaii_dev.adora.tbl__raw__adora__ad_daily_metrics;
