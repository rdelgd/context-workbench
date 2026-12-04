CREATE OR REPLACE VIEW __METRIC_VIEW__
WITH METRICS
LANGUAGE YAML
AS $$
version: 1.1
source: "__ADORA_SOURCE__"
comment: "Provisional dev metrics for Adora Meta campaign performance."
dimensions:
  - name: activity_date
    expr: date
  - name: campaign_id
    expr: campaign_id
  - name: campaign_name
    expr: campaign_name
  - name: account_name
    expr: account_name
measures:
  - name: spend
    expr: SUM(spend)
  - name: impressions
    expr: SUM(impressions)
  - name: clicks
    expr: SUM(clicks)
  - name: click_through_rate
    expr: MEASURE(clicks) / NULLIF(MEASURE(impressions), 0)
    comment: "Fraction of impressions that resulted in a click."
  - name: cost_per_click
    expr: MEASURE(spend) / NULLIF(MEASURE(clicks), 0)
  - name: view_content_events
    expr: SUM(conversions)
    comment: "Meta View Content events."
  - name: attributed_offline_purchases
    expr: SUM(offline_conversions)
    comment: "Meta-attributed offline purchases. Matching coverage may vary by brand."
  - name: cost_per_offline_purchase
    expr: MEASURE(spend) / NULLIF(MEASURE(attributed_offline_purchases), 0)
    comment: "Total spend divided by attributed offline purchases for the same slice, including zero-purchase days."
$$;
