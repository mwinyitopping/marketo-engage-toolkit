#!/usr/bin/env python3
"""Check a Marketo build spec for known traps before anyone builds or launches it.

  python3 check_spec.py spec.json

spec.json holds one object:

{
  "name": "WBN 2027-02 Payroll changes",
  "purpose": "marketing",               marketing, operational, lifecycle or scoring
  "expected_people": 1200,              written down before looking in Marketo
  "shown_people": 1230,                 what Marketo shows, once built
  "linked_to_salesforce_campaign": false,
  "new_salesforce_records": 0,          how many leads this will create there
  "way_back": "Deactivate, then remove members from flow",
  "launch_approved_by": "",
  "campaigns": [
    {
      "name": "Register",
      "starts": "trigger",              trigger or batch
      "trigger": "Fills Out Form",      leave empty for a batch
      "filters": ["Lifecycle Stage is not Customer"],
      "runs": "every time",             once, every time, or once every 1 days
      "flow": [
        {"action": "Send Email", "target": "Confirmation", "operational": true},
        {"action": "Change Data Value", "target": "Lifecycle Stage", "value": "Qualified",
         "only_if": "SFDC Type is not Contact"}
      ]
    }
  ]
}

It reads the spec only. It never sees the Marketo account. Standard library only.
"""
import json
import re
import sys

STOP, LOOK = "STOP", "LOOK"
GAP = 0.10  # house rule: expected and shown audience may differ by this much

KNOWN = {
    "send email", "send alert", "wait", "change score", "change data value", "change program status",
    "change program member data", "add to list", "remove from list", "remove from flow", "request campaign",
    "execute campaign", "call webhook", "interesting moment", "add to engagement program",
    "change engagement program stream", "change engagement program cadence", "change revenue stage", "do nothing",
    "add to sfdc campaign", "change status in sfdc campaign", "remove from sfdc campaign", "change owner",
    "convert person", "create task", "sync person to sfdc", "delete person", "delete person from sfdc",
    "delete from sfdc",
}
# Adobe: these put a person into Salesforce if they are not there yet.
INTO_SALESFORCE = {"add to sfdc campaign", "change status in sfdc campaign", "change owner", "convert person",
                   "create task", "sync person to sfdc"}
NOT_CONTACT = re.compile(r"not\s+(a\s+)?contact|\bis\s+(a\s+)?lead\b|:\s*lead\b")
STAGE = re.compile(r"lifecycle|\bstage\b")


def low(value):
    return " ".join(str(value or "").lower().split())


def load(path):
    try:
        with open(path, encoding="utf-8-sig") as handle:
            spec = json.load(handle)
    except OSError as error:
        sys.exit(f"Cannot read {path}: {error.strerror}")
    except json.JSONDecodeError as error:
        sys.exit(f"{path} is not valid JSON, line {error.lineno}: {error.msg}")
    if not isinstance(spec, dict) or not isinstance(spec.get("campaigns"), list) or not spec["campaigns"]:
        sys.exit("The spec needs a list called campaigns with at least one campaign. See --help.")
    for number, item in enumerate(spec["campaigns"], 1):
        if not isinstance(item, dict) or not isinstance(item.get("flow"), list) or not item["flow"]:
            sys.exit(f"Campaign {number} needs a flow with at least one step.")
        if low(item.get("starts")) not in ("trigger", "batch"):
            sys.exit(f"Campaign {number}: starts must be trigger or batch.")
        if not isinstance(item.get("filters", []), list):
            sys.exit(f"Campaign {number}: filters must be a list.")
        if any(not isinstance(step, dict) or not low(step.get("action")) for step in item["flow"]):
            sys.exit(f"Campaign {number}: every flow step needs an action.")
    return spec


def check_spec(spec):
    found = []

    def add(level, where, problem, fix):
        found.append((level, where, problem, fix))

    purpose = low(spec.get("purpose"))
    if purpose not in ("marketing", "operational", "lifecycle", "scoring"):
        add(LOOK, "Spec", "The purpose is missing or not one of the four kinds", "Say marketing, operational, lifecycle or scoring")
    campaigns = spec["campaigns"]
    waits = {low(c.get("name")): any(low(s["action"]) in ("wait", "call webhook") for s in c["flow"]) for c in campaigns}
    enters = bool(spec.get("linked_to_salesforce_campaign"))
    batch = any(low(c["starts"]) == "batch" for c in campaigns)

    for item in campaigns:
        where = item.get("name") or "Unnamed campaign"
        trigger, runs = low(item.get("trigger")), low(item.get("runs"))
        is_trigger = low(item["starts"]) == "trigger"
        filters = [low(f) for f in item.get("filters", [])]
        text = " | ".join(filters)
        if is_trigger and not trigger:
            add(STOP, where, "It starts on a trigger, but the trigger is not named", "Name the trigger")
        if not is_trigger and trigger:
            add(STOP, where, "A batch campaign cannot have a trigger. With one, it becomes a trigger campaign", "Choose one")
        if not runs:
            add(STOP, where, "It does not say how often a person can run through. Marketo's default is only once", "Set once, every time, or once every N days")
        if not filters:
            add(STOP if not is_trigger else LOOK, where, "No filters, so nobody is left out", "Add the audience and the standard exclusions")
        if is_trigger and "score" in text and "score" not in trigger:
            add(STOP, where, "It starts on one thing and checks a score. Score changes are low priority, so the old score may be read",
                "Start on the score change instead")

        for step in item["flow"]:
            action, target, value = low(step["action"]), low(step.get("target")), low(step.get("value"))
            guard = text + " | " + low(step.get("only_if"))
            if action not in KNOWN:
                add(LOOK, where, f'"{step["action"]}" is not an action this script knows', "Check this step by hand")
            if action == "send email" and step.get("operational") and purpose != "operational":
                add(STOP, where, f'"{step.get("target", "An email")}" is marked operational in a {purpose or "campaign"} spec. It would reach people who unsubscribed',
                    "Remove the operational setting, or move a needed confirmation into its own operational spec")
            if action in INTO_SALESFORCE:
                enters = True
            if action in ("sync person to sfdc", "change owner") and "queue" in target + value and not NOT_CONTACT.search(guard):
                add(STOP, where, "It can send a contact to a lead queue, which creates a duplicate lead", "Limit this step to people who are not contacts")
            if action == "sync person to sfdc" and not ("last name" in guard and "company" in guard):
                add(LOOK, where, "Salesforce refuses a lead without a last name and a company", "Filter for both, and send the rest to a repair list")
            if action == "change engagement program cadence" and "pause" in value + target and "member of engagement" not in guard:
                add(STOP, where, "Pausing someone who is not in the nurture adds them to it", "Filter for Member of Engagement Program first")
            if action == "execute campaign" and waits.get(target):
                add(STOP, where, f'It executes "{step.get("target")}", which has a wait or a webhook. That is not supported', "Use Request Campaign, or remove the wait")
            stage_step = action == "change revenue stage" or (action == "change data value" and STAGE.search(target))
            if stage_step:
                if purpose != "lifecycle":
                    add(STOP, where, "It changes the lifecycle stage from outside the lifecycle program", "Let the lifecycle campaigns do it")
                if not STAGE.search(guard):
                    add(STOP, where, "It changes the stage without checking the current one. A customer could become a new lead", "Filter on the current stage")
                if runs == "once":
                    add(STOP, where, "It changes the stage only once per person. People who come back are ignored", "Set it to every time")
            if action == "change score" and is_trigger and runs == "once" and "fit" not in target:
                add(LOOK, where, "This score is added only once per person", "Right for fit. For interest, use every time or once a day")
            same_field = target and trigger.startswith("data value changes") and target in trigger
            same_score = action == "change score" and "score" in trigger and (not target or target in trigger or trigger == "score is changed")
            if is_trigger and (same_field or same_score):
                add(LOOK, where, "It changes the thing that starts it, so it may start itself again", "Add a filter that is false after the change")
            if action.startswith("delete"):
                add(STOP, where, "It deletes records", "Export them first, name the approver, and run it on its own")

    expected, shown = spec.get("expected_people"), spec.get("shown_people")
    for label, count in (("expected_people", expected), ("shown_people", shown), ("new_salesforce_records", spec.get("new_salesforce_records"))):
        if count is not None and (isinstance(count, bool) or not isinstance(count, (int, float)) or count < 0):
            sys.exit(f"{label} must be a number, zero or higher.")
    if expected is None:
        add(STOP if batch else LOOK, "Spec", "The expected number of people is missing", "Write it down before looking at Marketo's number")
    elif shown is None:
        add(LOOK, "Spec", "Marketo's number of people is not filled in yet", "Add it after the build and run this again")
    elif abs(shown - expected) > GAP * max(expected, 1):
        add(STOP, "Spec", f"You expected {expected:,} people and Marketo shows {shown:,}", "Find out why before going on")
    if enters and spec.get("new_salesforce_records") is None:
        add(STOP, "Spec", "This can create people in Salesforce, and the spec does not say how many", "Count them, and get the Salesforce owner's yes")
    if not low(spec.get("way_back")):
        add(STOP, "Spec", "There is no way back", "Write how to stop it and what stopping does not undo")
    return sorted(found, key=lambda f: f[0] != STOP)


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(sys.argv) == 2 else 2
    spec = load(sys.argv[1])
    found = check_spec(spec)
    stops = sum(f[0] == STOP for f in found)
    print(f"BUILD SPEC CHECK: {spec.get('name', 'unnamed')}")
    if stops:
        print(f"Verdict: STOP. {stops} to fix, {len(found) - stops} to look at.")
    elif found:
        print(f"Verdict: LOOK FIRST. {len(found)} to look at.")
    else:
        print("Verdict: no known problem found.")
    for level, where, problem, fix in found:
        print(f"\n{level}  {where}\n  {problem}.\n  Fix: {fix}.")
    print("\nThis checks the spec, not the live account. It is not approval.")
    if not low(spec.get("launch_approved_by")):
        print("Nobody has approved a launch yet, so it stays switched off.")
    return 1 if stops else 0


if __name__ == "__main__":
    sys.exit(main())
