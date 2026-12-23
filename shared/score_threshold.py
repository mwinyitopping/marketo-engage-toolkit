#!/usr/bin/env python3
"""Pick the interest score that should send a person to sales, from past results.

  python3 score_threshold.py scores.csv --months 6 --capacity 120

scores.csv, either one row per person:   score,deal            (deal is yes or no)
or one row per score:                    score,people,deals
Include only people who passed the fit gate, or add a fit column and use --fit-gate.
Use the score as it was BEFORE a deal opened. Standard library only.
"""
import argparse
import math
import sys

from growth_common import InputError, number, pct, read_rows, settings, wilson

MIN_DEALS = 50  # house rule: with fewer deals, do not set a threshold from data


def load(path, gate):
    rows, columns = read_rows(path, ["score"], ["deal", "people", "deals", "fit"])
    grouped = "people" in columns and "deals" in columns
    if not grouped and "deal" not in columns:
        raise InputError("The file needs a deal column, or both people and deals")
    if gate is not None and "fit" not in columns:
        raise InputError("--fit-gate needs a fit column")
    result, dropped = [], 0
    for row in rows:
        where = row["line"]
        score = number(row["score"], f"{where}, score", allow_negative=True)
        if grouped:
            people, deals = number(row["people"], f"{where}, people"), number(row["deals"], f"{where}, deals")
            if people != int(people) or deals != int(deals) or deals > people:
                raise InputError(f"{where}: people and deals must be whole numbers, and deals cannot be more than people")
        else:
            answer = row["deal"].strip().lower()
            if answer not in ("yes", "no", "y", "n", "1", "0", "true", "false"):
                raise InputError(f"{where}, deal: write yes or no")
            people, deals = 1, int(answer in ("yes", "y", "1", "true"))
        if gate is not None and number(row["fit"], f"{where}, fit", allow_negative=True) < gate:
            dropped += people
            continue
        result.append((score, int(people), int(deals)))
    if not sum(r[1] for r in result):
        raise InputError("No people left to read")
    return result, int(dropped)


def bands(data, step):
    table = {}
    for score, people, deals in data:
        key = max(0, math.floor(score / step) * step)
        old = table.get(key, (0, 0))
        table[key] = (old[0] + people, old[1] + deals)
    return sorted(((k, *v) for k, v in table.items()), reverse=True)


def thresholds(table, months):
    people = deals = 0
    total = sum(row[2] for row in table)
    result = []
    for start, count, won in table:
        people, deals = people + count, deals + won
        result.append((start, people / months, deals / total if total else 0, deals / people if people else 0))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file")
    parser.add_argument("--months", type=float, required=True, help="how many months the file covers")
    parser.add_argument("--capacity", type=float, required=True, help="scored leads sales can work in a month")
    parser.add_argument("--step", type=float, default=10, help="width of a score group (default 10)")
    parser.add_argument("--fit-gate", type=float)
    args = parser.parse_args()
    try:
        if not all(math.isfinite(v) and v > 0 for v in (args.months, args.capacity, args.step)):
            raise InputError("--months, --capacity and --step must be above zero")
        settings()
        data, dropped = load(args.file, args.fit_gate)
    except InputError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    table = bands(data, args.step)
    people, deals = sum(r[1] for r in table), sum(r[2] for r in table)
    print(f"SCORE THRESHOLD: {people:,} people, {deals:,} deals, {args.months:g} months")
    if dropped:
        print(f"{dropped:,} people below the fit gate were left out.")
    print(f"\n{'score from':>10} {'people':>8} {'deals':>6} {'rate':>7}   80% range")
    for start, count, won in table:
        low, high = wilson(won, count, 0.80)
        print(f"{start:>10g} {count:>8,} {won:>6,} {pct(won / count):>7}   {pct(low)} to {pct(high)}")
    if deals < MIN_DEALS:
        print(f"\nCannot set a threshold from {deals} deals. House rule: wait for {MIN_DEALS}.")
        print("Until then, send sales direct requests, plus good-fit people who did two strong things in 30 days.")
        return 0
    options = thresholds(table, args.months)
    fitting = [o for o in options if o[1] <= args.capacity and o[0] > 0]
    pick = min(fitting) if fitting else None
    print(f"\n{'threshold':>10} {'a month':>8} {'deals caught':>13} {'rate':>7}")
    for option in options:
        mark = "  <- lowest that fits" if option is pick else "  over capacity" if option[1] > args.capacity else ""
        print(f"{option[0]:>10g} {option[1]:>8,.0f} {pct(option[2], 0):>13} {pct(option[3]):>7}{mark}")
    if pick:
        print(f"\nUse {pick[0]:g}. Sales gets about {pick[1]:,.0f} a month of the {args.capacity:,.0f} they can work.")
        print(f"It misses {pct(1 - pick[2], 0)} of past deals, so direct requests must skip the score.")
    else:
        print("\nNo threshold fits. Even the top group is more than sales can work, or everyone is in one group.")
        print("Tighten the fit gate, or add points that separate the strongest people.")
    # Compare neighbouring groups only when the ranges do not overlap.
    for (high_start, n1, d1), (low_start, n0, d0) in zip(table, table[1:]):
        if wilson(d0, n0, 0.80)[0] > wilson(d1, n1, 0.80)[1]:
            print(f"Warning: people from {low_start:g} buy more often than people from {high_start:g}. Fix the points before the threshold.")
    print("Past deals followed the old process, so this shows who bought, not who a new threshold would create.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
