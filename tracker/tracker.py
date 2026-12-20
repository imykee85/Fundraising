#!/usr/bin/env python3
"""Progress tracker for the $1M fundraising goal.

Usage:
  python3 tracker/tracker.py add --date 2026-12-20 --channel donation \
      --amount 25.00 --currency EUR --usd 27.10 --note "Donor name withheld"
  python3 tracker/tracker.py report

Entries live in tracker/ledger.csv. Each row stores the original amount and
currency, plus the USD equivalent you enter at the time (rates are not fetched,
so the USD value is recorded as received). Stdlib only.
"""
import argparse
import csv
import os
import sys
from collections import defaultdict
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, "ledger.csv")
GOAL_USD = 1_000_000.0
FIELDS = ["date", "channel", "amount", "currency", "usd", "note"]
CHANNELS = ["donation", "pre-order", "in-app", "grant", "investor", "equity", "other"]


def read_rows():
    if not os.path.exists(LEDGER):
        return []
    with open(LEDGER, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cmd_add(args):
    if args.channel not in CHANNELS:
        sys.exit(f"channel must be one of: {', '.join(CHANNELS)}")
    if args.usd < 0 or args.amount < 0:
        sys.exit("amounts must be zero or more")
    new_file = not os.path.exists(LEDGER)
    with open(LEDGER, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file:
            w.writeheader()
        w.writerow({
            "date": args.date or date.today().isoformat(),
            "channel": args.channel,
            "amount": f"{args.amount:.2f}",
            "currency": args.currency.upper(),
            "usd": f"{args.usd:.2f}",
            "note": args.note or "",
        })
    print("Added.")


def cmd_report(_args):
    rows = read_rows()
    total = 0.0
    by_channel = defaultdict(float)
    by_currency = defaultdict(float)
    for r in rows:
        usd = float(r["usd"])
        total += usd
        by_channel[r["channel"]] += usd
        by_currency[r["currency"]] += float(r["amount"])

    pct = total / GOAL_USD * 100
    print(f"Raised: ${total:,.2f} of ${GOAL_USD:,.0f} ({pct:.2f}%)")
    print(f"Remaining: ${max(GOAL_USD - total, 0):,.2f}")
    print(f"Entries: {len(rows)}")
    print("\nBy channel (USD):")
    for ch in CHANNELS:
        if ch in by_channel:
            print(f"  {ch:<10} ${by_channel[ch]:>14,.2f}")
    print("\nBy currency (original amount):")
    for cur in sorted(by_currency):
        print(f"  {cur:<10} {by_currency[cur]:>14,.2f}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add", help="record a contribution")
    a.add_argument("--date", help="YYYY-MM-DD (default: today)")
    a.add_argument("--channel", required=True, help="|".join(CHANNELS))
    a.add_argument("--amount", required=True, type=float, help="amount in original currency")
    a.add_argument("--currency", required=True, help="ISO code, e.g. USD, EUR")
    a.add_argument("--usd", required=True, type=float, help="USD equivalent at time received")
    a.add_argument("--note", default="")
    a.set_defaults(func=cmd_add)

    r = sub.add_parser("report", help="show progress toward the goal")
    r.set_defaults(func=cmd_report)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
