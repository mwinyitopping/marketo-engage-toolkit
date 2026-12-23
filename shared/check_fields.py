#!/usr/bin/env python3
"""Check a field sheet before Marketo and Salesforce sync.

  python3 check_fields.py fields.csv

Columns: field, object, owner, marketo_writes, salesforce_writes, reason
Optional: marketo_name, salesforce_name, first_touch, blocked, needed_on_deal, maps_to_deal
object is lead, contact, account, opportunity or marketo only. Yes and no columns take yes or no.
Standard library only.
"""
import re
import sys

from growth_common import InputError, read_rows

REQUIRED = ["field", "object", "owner", "marketo_writes", "salesforce_writes", "reason"]
OPTIONAL = ["marketo_name", "salesforce_name", "first_touch", "blocked", "needed_on_deal", "maps_to_deal"]
OBJECTS = {"lead", "contact", "account", "opportunity", "marketo only"}


def plain(name):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"__c$", "", str(name or "").strip().lower()))


def yes(row, column):
    text = str(row.get(column) or "").strip().lower()
    if text in ("yes", "y", "true", "1"):
        return True
    if text in ("no", "n", "false", "0", ""):
        return False
    raise InputError(f"{row['line']}, {column}: write yes or no, not {text!r}")


def check_fields(rows):
    stop, look, seen = [], [], {}
    for row in rows:
        name = row["field"].strip() or row["line"]
        kind = row["object"].strip().lower()
        if kind not in OBJECTS:
            raise InputError(f"{row['line']}: object must be one of {', '.join(sorted(OBJECTS))}")
        writes, crm_writes = yes(row, "marketo_writes"), yes(row, "salesforce_writes")
        if not row["reason"].strip():
            stop.append(f"{name}: no reason to sync it. Hide it from the sync user before the first sync. Synced fields cannot be deleted from Marketo.")
        if not row["owner"].strip():
            stop.append(f"{name}: nobody owns it. Name one person or team.")
        if kind in ("account", "opportunity") and writes:
            stop.append(f"{name}: Marketo is meant to write to an {kind} field. That sync only runs from Salesforce to Marketo.")
        elif writes and crm_writes:
            look.append(f"{name}: both systems write to it. If they change it at the same moment, Marketo wins. Agree on one writer.")
        if yes(row, "first_touch") and not yes(row, "blocked"):
            stop.append(f"{name}: a first-touch field that later updates can overwrite. Block field updates.")
        if yes(row, "needed_on_deal") and kind in ("lead", "contact") and not yes(row, "maps_to_deal"):
            stop.append(f"{name}: needed on the deal but not mapped, so it is lost when the lead is converted.")
        # The same name on lead and contact is one Marketo field, so compare within an object.
        for label in {plain(row["field"]), plain(row.get("marketo_name")), plain(row.get("salesforce_name"))} - {""}:
            earlier = seen.setdefault((kind if kind != "marketo only" else "lead", label), name)
            message = f"{name}: looks the same as {earlier}. Settle on one before the first sync, or you get two fields."
            if earlier is not name and message not in stop:
                stop.append(message)
    return stop, look


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(sys.argv) == 2 else 2
    try:
        rows, _ = read_rows(sys.argv[1], REQUIRED, OPTIONAL)
        stop, look = check_fields(rows)
    except InputError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    print(f"FIELD CHECK: {len(rows)} fields, {len(stop)} to fix before syncing, {len(look)} to agree on")
    for title, lines in (("Fix before the first sync", stop), ("Agree on", look)):
        if lines:
            print(f"\n{title}")
            for line in lines:
                print(f"- {line}")
    if not stop and not look:
        print("No known problem found. The Salesforce admin still has to confirm what the sync user can see.")
    return 1 if stop else 0


if __name__ == "__main__":
    sys.exit(main())
