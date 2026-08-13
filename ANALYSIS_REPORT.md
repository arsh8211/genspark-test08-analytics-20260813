# Commerce Analytics Report

**Dataset:** `commerce-analytics/channel_daily.csv` (224 rows; one row per date × channel)
**Period covered:** 2026-06-01 through 2026-07-26 (56 calendar days)
**Channels:** Search, Social, Email, Affiliate
**Metric definitions:** per `commerce-analytics/DATA_DICTIONARY.md`
- Net revenue = `revenue_jpy - refunds_jpy`
- Conversion rate = `orders / sessions`
- ROAS = `revenue_jpy / ad_spend_jpy` (gross revenue, as instructed by the data dictionary)

All monetary figures below are in **JPY**. All numbers in this report were produced by running `python3 analysis.py` against the unmodified CSV — see "Analysis method" at the end of this document. Figures marked as findings are **calculated results**; anything under "Executive interpretation" that is a suggestion rather than a measured number is explicitly labeled as a **recommendation**, not a fact from the data.

---

## 1. Overall summary (all channels, full period)

| Metric | Value |
|---|---|
| Total sessions | 192,799 |
| Total orders | 7,519 |
| Gross revenue | ¥63,818,400 JPY |
| Refunds | ¥1,933,544 JPY |
| Net revenue | ¥61,884,856 JPY |
| Overall conversion rate | 3.90% (7,519 / 192,799) |
| Total ad spend | ¥14,375,000 JPY |
| Overall ROAS (gross revenue / ad spend) | 4.44x |

---

## 2. Channel performance (aggregated over full period)

| Channel | Sessions | Orders | Gross Revenue (JPY) | Refunds (JPY) | Net Revenue (JPY) | Conversion Rate | Ad Spend (JPY) | ROAS |
|---|---|---|---|---|---|---|---|---|
| Affiliate | 36,500 | 1,276 | 10,463,200 | 366,212 | 10,096,988 | 3.50% | 1,963,000 | 5.33x |
| Email | 30,869 | 1,850 | 15,725,000 | 314,500 | 15,410,500 | 5.99% | 838,500 | 18.75x |
| Search | 70,089 | 2,804 | 25,236,000 | 757,080 | 24,478,920 | 4.00% | 6,717,000 | 3.76x |
| Social | 55,341 | 1,589 | 12,394,200 | 495,752 | 11,898,448 | 2.87% | 4,856,500 | 2.55x |

(Rows sum to the overall totals in Section 1: sessions 192,799; orders 7,519; gross revenue ¥63,818,400; refunds ¥1,933,544; ad spend ¥14,375,000.)

---

## 3. Channel rankings

- **Highest ROAS:** Email — **18.75x**
- **Highest conversion rate:** Email — **5.99%**
- **Channel contributing the most net revenue:** Search — **¥24,478,920 JPY** (39.6% of total net revenue)

Email is the standout efficiency channel on both ROAS and conversion rate, but it operates on the smallest ad-spend base (¥838,500 JPY) and produces the least net revenue in absolute JPY of the four channels. Search generates the largest single share of net revenue but at markedly lower efficiency (ROAS 3.76x, roughly 1/5 of Email's), and it consumes 46.7% of total ad spend (¥6,717,000 of ¥14,375,000 JPY).

---

## 4. Anomaly analysis

**Method:** For each channel, a per-channel z-score was computed across all 56 days for five metrics (sessions, ad spend, conversion rate, refund rate, ROAS), using that channel's own mean and standard deviation. Any daily observation with `|z| > 3` was flagged.

**Most important anomaly identified:**

**2026-07-15, Social channel** — a single-day, isolated spike/drop across five metrics simultaneously:

| Metric | 2026-07-15 value | Social channel mean (56-day) | Z-score |
|---|---|---|---|
| Sessions | 3,000 | 988.2 | +7.35 |
| Ad spend (JPY) | 180,000 | 86,723 | +7.31 |
| Conversion rate | 0.60% | 2.96% | −7.38 |
| ROAS | 0.78x | 2.59x | −6.59 |
| Refund rate | 3.99% | 4.00% | −7.42 (magnitude driven by the surrounding shift, not the refund rate itself, which is near-normal) |

On every other day in the dataset, Social sessions sit in a tight ~880–1,030 range and ad spend sits in a tight ~¥82,000–¥88,000 JPY band. On 2026-07-15, Social sessions jumped roughly 3x to 3,000 and ad spend jumped roughly 2x to ¥180,000 JPY — yet orders that day were only 18 (below the typical ~27–31 orders/day for Social), gross revenue was ¥140,400 JPY (below typical days), and ROAS collapsed to 0.78x (spend exceeded gross revenue on that single day). No other channel (Search, Email, Affiliate) shows any comparable disruption on 2026-07-15 or any other date — the anomaly is isolated to Social on that one day.

**Why it matters:** This is the single clearest data point in the dataset showing acquisition spend decoupled from revenue outcomes. A large, one-day surge in paid Social traffic and spend produced disproportionately few conversions and pushed daily Social ROAS to well below 1x (i.e., that day's Social spend was not recovered by that day's Social gross revenue). This pattern is consistent with several possible explanations that the data alone cannot distinguish: a low-quality/mistargeted campaign burst, a paid-traffic or bot-quality issue, a tracking/attribution glitch that misallocated sessions or spend to Social, or a one-off promotional push that did not convert as expected. Whatever the cause, it represents a concrete, quantifiable efficiency loss and warrants direct investigation rather than being smoothed over in aggregate channel metrics (the aggregate Social ROAS of 2.55x already reflects the drag from this single day).

---

## 5. Executive interpretation

### Key findings (calculated results)
- Overall, the business converts at **3.90%** of sessions to orders and returns **4.44x** gross ROAS on ad spend across all channels combined, for a net revenue of **¥61,884,856 JPY** after **¥1,933,544 JPY** in refunds (refunds equal ~3.0% of gross revenue).
- **Email** is by far the most efficient acquisition channel (18.75x ROAS, 5.99% conversion rate) but is the smallest in scale (¥838,500 JPY spend, ¥15,725,000 JPY gross revenue).
- **Search** is the largest revenue driver in absolute terms (¥24,478,920 JPY net revenue, 39.6% of total) but is far less efficient than Email (3.76x ROAS) and consumes the largest ad-spend budget (46.7% of total spend).
- **Social** is the least efficient channel on both ROAS (2.55x) and conversion rate (2.87%), and it also carries the highest refund rate as a share of revenue among the four channels (495,752 / 12,394,200 ≈ 4.0%).
- **Affiliate** sits in the middle on most metrics (5.33x ROAS, 3.50% conversion rate) and is the smallest revenue contributor (¥10,096,988 JPY net revenue).
- A single-day anomaly in Social on 2026-07-15 (session/spend spike with collapsed conversion and sub-1x ROAS) is the most significant irregular event found in the daily/channel data (see Section 4).

### What appears to be working
- **Email marketing** is highly efficient relative to spend — it returns the best ROAS and conversion rate of any channel by a wide margin, suggesting the current email program (targeting, list quality, or offer relevance) is well matched to its audience.
- **Search** delivers the largest net revenue base and has a conversion rate (4.00%) close to the overall average, indicating it is a reliable, high-volume revenue channel even though its efficiency trails Email.

### What deserves investigation (not proven causes — flagged for further review)
- The 2026-07-15 Social spike (Section 4) — the specific campaign, targeting change, tracking event, or data entry associated with that date should be identified, since it materially dragged down Social's aggregate efficiency.
- Social's overall low conversion rate (2.87%, the lowest of the four channels) and low ROAS (2.55x, the lowest of the four channels) — whether this reflects channel-appropriate top-of-funnel traffic that isn't expected to convert as directly, audience/targeting quality, or landing-page/offer mismatch cannot be determined from this dataset alone.
- Search's comparatively high ad-spend intensity relative to its ROAS — whether spend could be reallocated toward higher-efficiency channels (e.g., Email) without proportionally losing revenue is a question the data raises but does not answer.
- Refund levels vary by channel (Affiliate 3.5%, Social 4.0%, Search 3.0%, Email 2.0% of gross revenue) — the higher refund shares in Affiliate and Social versus Email/Search may merit a look at fulfillment or expectation-setting differences by channel.

### Recommended actions (recommendations — not derived facts)
1. **Investigate the 2026-07-15 Social anomaly directly with the team/systems that ran that day's campaign and tracking**, to confirm whether it was a deliberate spend/targeting change, a tracking error, or a data-quality issue, and to prevent recurrence of a sub-1x ROAS day.
2. **Test incremental reallocation of ad spend from Social (and potentially a portion of Search) toward Email-adjacent tactics** (e.g., expanding email list acquisition, or piloting Email-like targeting/offers on other channels), given Email's outsized ROAS and conversion-rate advantage — as a test, not an assumption that results will transfer 1:1.
3. **Review refund drivers for Affiliate and Social specifically** (the two channels with the highest refund share of gross revenue), to determine whether product/expectation mismatch, quality of referred traffic, or fulfillment issues are contributing, since reducing refunds directly improves net revenue without needing additional acquisition spend.

---

## Limitations and uncertainties

- This is a synthetic benchmark dataset; findings and recommendations apply only to this dataset and should not be interpreted as real business facts.
- The dataset contains no information on order value distribution, customer identity, product mix, or campaign metadata — the root cause of the 2026-07-15 Social anomaly cannot be determined from this file alone; it is flagged for investigation, not diagnosed.
- ROAS uses gross revenue per the data dictionary's instruction; a refund-adjusted ("net") ROAS was not substituted, though it would be somewhat lower for every channel, proportionally more so for higher-refund channels (Affiliate, Social).
- Anomaly detection used a per-channel z-score threshold of |z| > 3 across five metrics; this is one reasonable statistical method among several and may not surface anomalies with smaller magnitude or anomalies spread across multiple correlated days rather than concentrated in one.
- No hypothesis testing or confidence intervals were computed; all comparisons are descriptive point estimates from the full-period aggregates.
