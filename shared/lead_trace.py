#!/usr/bin/env python3
"""Find where source and click ID get lost between form and deal, and what each campaign really costs.

  python3 lead_trace.py leads.csv --spend spend.csv --today 2027-07-01 --cycle-days 90

leads.csv: lead_id, created, campaign, source, accepted, deal_id, deal_source
Optional:  click_id, deal_click_id, contact_role
One row per person. accepted and contact_role take yes or no. deal_id is empty if there is no deal.
spend.csv: campaign, spend. Extra rows for one campaign are added up. Use the spend for the same dates as the leads.
--click-source limits the click ID check to sources with this word (default google).
Standard library only.
"""
import argparse
import sys
from datetime import timedelta

from growth_common import InputError, day, money, number, pct, read_rows


def flag(row, column):
    text = str(row.get(column) or "").strip().lower()
    if text in ("yes", "y", "true", "1"):
        return True
    if text in ("no", "n", "false", "0", ""):
        return False
    raise InputError(f"{row['line']}, {column}: write yes or no")


def text(row, column):
    return str(row.get(column) or "").strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("leads")
    parser.add_argument("--spend")
    parser.add_argument("--today", help="YYYY-MM-DD, needed with --cycle-days")
    parser.add_argument("--cycle-days", type=int, help="usual days from first contact to a deal")
    parser.add_argument("--click-source", default="google")
    args = parser.parse_args()
    try:
        rows, columns = read_rows(args.leads, ["lead_id", "created", "campaign", "source", "accepted", "deal_id", "deal_source"],
                                  ["click_id", "deal_click_id", "contact_role"])
        ids = [text(r, "lead_id") for r in rows]
        repeated = sorted({i for i in ids if i and ids.count(i) > 1}) if len(set(ids)) != len(ids) else []
        if repeated or not all(ids):
            raise InputError(f"Each person needs one row with a lead_id. Repeated: {', '.join(repeated[:5]) or 'empty ones'}")
        dates = [day(r["created"], f"{r['line']}, created") for r in rows]
        for r in rows:
            r["ok"] = flag(r, "accepted")
        spend = {}
        if args.spend:
            for r in read_rows(args.spend, ["campaign", "spend"])[0]:
                name = text(r, "campaign")
                spend[name] = spend.get(name, 0) + number(r["spend"], f"{r['line']}")
        if args.cycle_days is not None and (not args.today or args.cycle_days < 0):
            raise InputError("--cycle-days needs --today, and cannot be negative")
        today = day(args.today, "--today") if args.today else None
    except InputError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    deals = [r for r in rows if text(r, "deal_id")]
    print(f"LEAD TRACE: {len(rows):,} people created {min(dates)} to {max(dates)}, {len(deals):,} with a deal")
    print("\nWhere it gets lost")

    def line(label, missing, total):
        print(f"- {label}: {missing:,} of {total:,}" + (f" ({pct(missing / total, 0)})" if total else ""))

    line("People with no source", sum(not text(r, "source") for r in rows), len(rows))
    known = [r for r in deals if text(r, "source")]
    line("Deals that lost the source the person had", sum(not text(r, "deal_source") for r in known), len(known))
    word = args.click_source.lower()
    if "click_id" in columns:
        paid = [r for r in rows if word in text(r, "source").lower()]
        line(f"{args.click_source.title()} people with no click ID", sum(not text(r, "click_id") for r in paid), len(paid))
        if "deal_click_id" in columns:
            had = [r for r in deals if text(r, "click_id")]
            line("Deals that lost the click ID the person had", sum(not text(r, "deal_click_id") for r in had), len(had))
    if "contact_role" in columns:
        line("Deals with no contact role", sum(not flag(r, "contact_role") for r in deals), len(deals))

    groups = {}
    for r in rows:
        g = groups.setdefault(text(r, "campaign") or "(no campaign)", [0, 0, 0])
        g[0] += 1
        g[1] += r["ok"]
        g[2] += bool(text(r, "deal_id"))
    width = max(len("campaign"), *(len(n) for n in list(groups) + list(spend)))

    def cost(name, count):
        if name not in spend or not count:
            return "-"
        each = spend[name] / count
        return money(round(each) if each >= 10 else each)

    print(f"\n{'campaign':<{width}} {'spend':>9} {'people':>7} {'each':>8} {'accepted':>9} {'each':>8} {'deals':>6} {'each':>8}")
    for name in sorted(set(groups) | set(spend), key=lambda n: (-spend.get(n, 0), n)):
        n, ok, won = groups.get(name, (0, 0, 0))
        total = money(spend[name]) if name in spend else "-"
        print(f"{name:<{width}} {total:>9} {n:>7,} {cost(name, n):>8} {ok:>9,} {cost(name, ok):>8} {won:>6,} {cost(name, won):>8}")
    priced = [n for n in groups if n in spend]
    if len(priced) > 1:
        by_person = min(priced, key=lambda n: spend[n] / groups[n][0])
        with_deals = [n for n in priced if groups[n][2]]
        if with_deals:
            by_deal = min(with_deals, key=lambda n: spend[n] / groups[n][2])
            if by_person != by_deal:
                print(f"\nCheapest per person: {by_person}. Cheapest per deal: {by_deal}. They are not the same campaign.")
    small = [n for n in groups if groups[n][2] < 10]
    if small:
        print(f"Fewer than 10 deals, so read the cost per deal as a hint: {', '.join(sorted(small))}.")
    if args.cycle_days is not None:
        young = sum(d > today - timedelta(args.cycle_days) for d in dates)
        if young:
            print(f"{young:,} people arrived less than {args.cycle_days} days before {today}. Their deals may still come, so do not judge them yet.")
    print("This shows which campaign the person came from. It does not prove the campaign caused the deal.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
