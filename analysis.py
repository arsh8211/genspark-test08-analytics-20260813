#!/usr/bin/env python3
"""
analysis.py — Reproducible analysis for the commerce-analytics benchmark dataset.

Data source: commerce-analytics/channel_daily.csv
Metric definitions: commerce-analytics/DATA_DICTIONARY.md

Metric definitions used (per DATA_DICTIONARY.md):
    net_revenue_jpy   = revenue_jpy - refunds_jpy
    conversion_rate   = orders / sessions
    ROAS              = revenue_jpy / ad_spend_jpy   (gross revenue, as instructed)

Run:
    python3 analysis.py

Output:
    Prints all computed metrics to stdout. These numbers are the source of
    truth for ANALYSIS_REPORT.md — every figure in that report is copied
    from this script's output.
"""

import csv
import statistics
from collections import defaultdict
from pathlib import Path

CSV_PATH = Path(__file__).parent / "commerce-analytics" / "channel_daily.csv"


def load_rows(path=CSV_PATH):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append({
                "date": r["date"],
                "channel": r["channel"],
                "sessions": int(r["sessions"]),
                "orders": int(r["orders"]),
                "revenue_jpy": int(r["revenue_jpy"]),
                "refunds_jpy": int(r["refunds_jpy"]),
                "ad_spend_jpy": int(r["ad_spend_jpy"]),
            })
    return rows


def fmt_jpy(x):
    return f"¥{x:,.0f} JPY"


def overall_summary(rows):
    total_sessions = sum(r["sessions"] for r in rows)
    total_orders = sum(r["orders"] for r in rows)
    gross_revenue = sum(r["revenue_jpy"] for r in rows)
    refunds = sum(r["refunds_jpy"] for r in rows)
    net_revenue = gross_revenue - refunds
    conversion_rate = total_orders / total_sessions if total_sessions else 0.0
    total_ad_spend = sum(r["ad_spend_jpy"] for r in rows)
    overall_roas = gross_revenue / total_ad_spend if total_ad_spend else 0.0

    print("=" * 70)
    print("OVERALL SUMMARY (2026-06-01 through 2026-07-26)")
    print("=" * 70)
    print(f"Total sessions:        {total_sessions:,}")
    print(f"Total orders:          {total_orders:,}")
    print(f"Gross revenue:         {fmt_jpy(gross_revenue)}")
    print(f"Refunds:               {fmt_jpy(refunds)}")
    print(f"Net revenue:           {fmt_jpy(net_revenue)}")
    print(f"Overall conversion rate: {conversion_rate*100:.2f}%")
    print(f"Total ad spend:        {fmt_jpy(total_ad_spend)}")
    print(f"Overall ROAS (gross revenue / ad spend): {overall_roas:.2f}x")
    print()
    return {
        "total_sessions": total_sessions,
        "total_orders": total_orders,
        "gross_revenue": gross_revenue,
        "refunds": refunds,
        "net_revenue": net_revenue,
        "conversion_rate": conversion_rate,
        "total_ad_spend": total_ad_spend,
        "overall_roas": overall_roas,
    }


def channel_summary(rows):
    by_channel = defaultdict(lambda: {
        "sessions": 0, "orders": 0, "revenue_jpy": 0,
        "refunds_jpy": 0, "ad_spend_jpy": 0,
    })
    for r in rows:
        c = by_channel[r["channel"]]
        c["sessions"] += r["sessions"]
        c["orders"] += r["orders"]
        c["revenue_jpy"] += r["revenue_jpy"]
        c["refunds_jpy"] += r["refunds_jpy"]
        c["ad_spend_jpy"] += r["ad_spend_jpy"]

    results = {}
    print("=" * 70)
    print("CHANNEL PERFORMANCE (aggregated over full period)")
    print("=" * 70)
    header = (f"{'Channel':10} {'Sessions':>9} {'Orders':>7} "
              f"{'GrossRev(JPY)':>14} {'Refunds(JPY)':>13} {'NetRev(JPY)':>13} "
              f"{'ConvRate':>9} {'AdSpend(JPY)':>13} {'ROAS':>7}")
    print(header)
    for channel, c in sorted(by_channel.items()):
        net_revenue = c["revenue_jpy"] - c["refunds_jpy"]
        conv_rate = c["orders"] / c["sessions"] if c["sessions"] else 0.0
        roas = c["revenue_jpy"] / c["ad_spend_jpy"] if c["ad_spend_jpy"] else 0.0
        results[channel] = {
            **c,
            "net_revenue_jpy": net_revenue,
            "conversion_rate": conv_rate,
            "roas": roas,
        }
        print(f"{channel:10} {c['sessions']:>9,} {c['orders']:>7,} "
              f"{c['revenue_jpy']:>14,} {c['refunds_jpy']:>13,} {net_revenue:>13,} "
              f"{conv_rate*100:>8.2f}% {c['ad_spend_jpy']:>13,} {roas:>6.2f}x")
    print()
    return results


def rankings(channel_results):
    print("=" * 70)
    print("CHANNEL RANKINGS")
    print("=" * 70)
    best_roas = max(channel_results.items(), key=lambda kv: kv[1]["roas"])
    best_conv = max(channel_results.items(), key=lambda kv: kv[1]["conversion_rate"])
    best_net_rev = max(channel_results.items(), key=lambda kv: kv[1]["net_revenue_jpy"])
    print(f"Highest ROAS:              {best_roas[0]} ({best_roas[1]['roas']:.2f}x)")
    print(f"Highest conversion rate:   {best_conv[0]} ({best_conv[1]['conversion_rate']*100:.2f}%)")
    print(f"Most net revenue:          {best_net_rev[0]} ({fmt_jpy(best_net_rev[1]['net_revenue_jpy'])})")
    print()
    return {
        "best_roas_channel": best_roas[0],
        "best_conv_channel": best_conv[0],
        "best_net_revenue_channel": best_net_rev[0],
    }


def daily_channel_table(rows):
    """Build per-(date,channel) derived metrics for anomaly detection."""
    table = []
    for r in rows:
        conv_rate = r["orders"] / r["sessions"] if r["sessions"] else 0.0
        roas = r["revenue_jpy"] / r["ad_spend_jpy"] if r["ad_spend_jpy"] else 0.0
        net_revenue = r["revenue_jpy"] - r["refunds_jpy"]
        refund_rate = r["refunds_jpy"] / r["revenue_jpy"] if r["revenue_jpy"] else 0.0
        table.append({
            **r,
            "conversion_rate": conv_rate,
            "roas": roas,
            "net_revenue_jpy": net_revenue,
            "refund_rate": refund_rate,
        })
    return table


def anomaly_detection(daily_table):
    """
    Detect anomalies using a per-channel z-score approach on key daily metrics
    (sessions, ad_spend, conversion_rate, refund_rate, roas). Flags points more
    than 3 standard deviations from that channel's mean.
    """
    print("=" * 70)
    print("ANOMALY DETECTION (per-channel z-scores, |z| > 3 flagged)")
    print("=" * 70)

    by_channel = defaultdict(list)
    for row in daily_table:
        by_channel[row["channel"]].append(row)

    metrics = ["sessions", "ad_spend_jpy", "conversion_rate", "refund_rate", "roas"]
    anomalies = []

    for channel, day_rows in by_channel.items():
        day_rows_sorted = sorted(day_rows, key=lambda r: r["date"])
        for metric in metrics:
            values = [r[metric] for r in day_rows_sorted]
            mean = statistics.mean(values)
            stdev = statistics.pstdev(values)
            if stdev == 0:
                continue
            for r in day_rows_sorted:
                z = (r[metric] - mean) / stdev
                if abs(z) > 3:
                    anomalies.append({
                        "date": r["date"],
                        "channel": channel,
                        "metric": metric,
                        "value": r[metric],
                        "mean": mean,
                        "stdev": stdev,
                        "z": z,
                    })

    anomalies.sort(key=lambda a: -abs(a["z"]))
    for a in anomalies:
        print(f"{a['date']}  {a['channel']:10} metric={a['metric']:16} "
              f"value={a['value']:.4f}  channel_mean={a['mean']:.4f}  z={a['z']:+.2f}")
    print()
    return anomalies


def main():
    rows = load_rows()
    overall = overall_summary(rows)
    channel_results = channel_summary(rows)
    ranks = rankings(channel_results)
    daily_table = daily_channel_table(rows)
    anomalies = anomaly_detection(daily_table)

    print("=" * 70)
    print("DONE")
    print("=" * 70)
    return {
        "overall": overall,
        "channel_results": channel_results,
        "rankings": ranks,
        "anomalies": anomalies,
    }


if __name__ == "__main__":
    main()
