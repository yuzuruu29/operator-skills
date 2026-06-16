#!/usr/bin/env python3
"""
Monthly profit-and-loss summary from a transactions CSV.

Reads a CSV with columns: date (YYYY-MM-DD), amount (positive = income,
negative = expense), category, and optional description. Prints a per-month
income/expense/net table, expenses grouped by category, and an optional runway
estimate based on the average monthly net burn.

Dependencies: Python 3.8+ standard library only.

Usage:
    python pnl.py transactions.csv
    python pnl.py transactions.csv --cash 120000
"""

import argparse
import csv
import sys
from collections import defaultdict
from decimal import Decimal


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        required = {"date", "amount", "category"}
        missing = required - set(h.strip() for h in (reader.fieldnames or []))
        if missing:
            sys.exit(f"CSV is missing required column(s): {', '.join(sorted(missing))}")
        for r in reader:
            rows.append({
                "month": r["date"].strip()[:7],
                "amount": Decimal(r["amount"].strip() or "0"),
                "category": (r["category"].strip() or "uncategorized"),
            })
    return rows


def summarize(rows):
    months = defaultdict(lambda: {"income": Decimal("0"), "expense": Decimal("0")})
    by_cat = defaultdict(Decimal)
    for r in rows:
        amt = r["amount"]
        if amt >= 0:
            months[r["month"]]["income"] += amt
        else:
            months[r["month"]]["expense"] += amt
            by_cat[r["category"]] += amt
    return months, by_cat


def fmt(d):
    return f"{d:,.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_path")
    ap.add_argument("--cash", type=float, default=None,
                    help="Current cash on hand, to estimate runway in months.")
    args = ap.parse_args()

    rows = load(args.csv_path)
    if not rows:
        sys.exit("No transactions found.")
    months, by_cat = summarize(rows)

    print("# Profit and Loss\n")
    print("| Month | Income | Expense | Net |")
    print("| --- | ---: | ---: | ---: |")
    total_net = Decimal("0")
    for m in sorted(months):
        inc = months[m]["income"]
        exp = months[m]["expense"]
        net = inc + exp
        total_net += net
        flag = "  (loss)" if net < 0 else ""
        print(f"| {m} | {fmt(inc)} | {fmt(exp)} | {fmt(net)}{flag} |")
    print(f"\n**Net across all months:** {fmt(total_net)}\n")

    print("## Expenses by category\n")
    print("| Category | Total |")
    print("| --- | ---: |")
    for cat, total in sorted(by_cat.items(), key=lambda kv: kv[1]):
        print(f"| {cat} | {fmt(total)} |")

    if args.cash is not None:
        n = len(months)
        avg_net = total_net / Decimal(n)
        print()
        if avg_net >= 0:
            print(f"**Runway:** profitable on average ({fmt(avg_net)}/month). "
                  f"Cash on hand: {fmt(Decimal(str(args.cash)))}.")
        else:
            months_left = Decimal(str(args.cash)) / (-avg_net)
            print(f"**Runway:** about {months_left:.1f} months at the average "
                  f"burn of {fmt(-avg_net)}/month.")


if __name__ == "__main__":
    main()
