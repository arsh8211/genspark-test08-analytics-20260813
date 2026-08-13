# Commerce Analytics Dataset

Synthetic benchmark dataset.

## Period

2026-06-01 through 2026-07-26.

## Grain

One row per date and marketing channel.

## Columns

- `date`: calendar date
- `channel`: acquisition channel
- `sessions`: sessions attributed to the channel
- `orders`: completed orders
- `revenue_jpy`: gross order revenue in JPY
- `refunds_jpy`: refunded revenue in JPY
- `ad_spend_jpy`: acquisition spend in JPY

## Metric definitions

Net revenue:

revenue_jpy - refunds_jpy

Conversion rate:

orders / sessions

ROAS:

revenue_jpy / ad_spend_jpy

Use gross revenue for ROAS unless you clearly label an alternative metric.
